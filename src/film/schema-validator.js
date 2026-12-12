const META = new Set(["$schema","$id","title","description","default","examples","format"]);
const SUPPORTED = new Set(["$schema","$id","title","description","default","examples","format","$ref","$defs","type","required","properties","additionalProperties","enum","const","pattern","minLength","maxLength","minimum","maximum","exclusiveMinimum","exclusiveMaximum","minItems","maxItems","uniqueItems","items"]);
function pointer(root, ref) {
  if (!ref.startsWith("#/")) throw new Error("Only local JSON Pointer $ref values are allowed");
  return ref.slice(2).split("/").map(s=>s.replace(/~1/g,"/").replace(/~0/g,"~")).reduce((v,k)=>v?.[k],root);
}
function matchesType(value,type) {
  const types=Array.isArray(type)?type:[type];
  return types.some(t=>t==="null"?value===null:t==="array"?Array.isArray(value):t==="object"?value!==null&&typeof value==="object"&&!Array.isArray(value):t==="integer"?Number.isInteger(value):t==="number"?typeof value==="number"&&Number.isFinite(value):t==="string"?typeof value==="string":t==="boolean"?typeof value==="boolean":false);
}
function validateSchema(value,schema,root=schema,path="$",errors=[]) {
  if (!schema || typeof schema!=="object" || Array.isArray(schema)) { errors.push({path,code:"SCHEMA_INVALID",message:"Schema node must be an object"}); return errors; }
  for (const key of Object.keys(schema)) if (!SUPPORTED.has(key)) errors.push({path,code:"SCHEMA_KEYWORD_UNSUPPORTED",message:`Unsupported schema keyword: ${key}`});
  if (schema.$ref) {
    const target=pointer(root,schema.$ref);
    if (!target) errors.push({path,code:"REF_NOT_FOUND",message:`Unresolved local reference ${schema.$ref}`});
    else validateSchema(value,target,root,path,errors);
  }
  if (schema.const!==undefined && value!==schema.const) errors.push({path,code:"CONST",message:`Expected constant ${JSON.stringify(schema.const)}`});
  if (schema.enum && !schema.enum.some(v=>Object.is(v,value))) errors.push({path,code:"ENUM",message:"Value is not in allowed enum"});
  if (schema.type && !matchesType(value,schema.type)) { errors.push({path,code:"TYPE",message:`Expected type ${[].concat(schema.type).join("|")}`}); return errors; }
  if (typeof value==="string") {
    if (schema.minLength!==undefined&&value.length<schema.minLength) errors.push({path,code:"MIN_LENGTH",message:`Minimum length is ${schema.minLength}`});
    if (schema.maxLength!==undefined&&value.length>schema.maxLength) errors.push({path,code:"MAX_LENGTH",message:`Maximum length is ${schema.maxLength}`});
    if (schema.pattern&&!new RegExp(schema.pattern).test(value)) errors.push({path,code:"PATTERN",message:"String does not match required pattern"});
    if (schema.format==="date-time"&&Number.isNaN(Date.parse(value))) errors.push({path,code:"FORMAT_DATE_TIME",message:"Expected an ISO date-time"});
  }
  if (typeof value==="number") {
    if (schema.minimum!==undefined&&value<schema.minimum) errors.push({path,code:"MINIMUM",message:`Minimum is ${schema.minimum}`});
    if (schema.maximum!==undefined&&value>schema.maximum) errors.push({path,code:"MAXIMUM",message:`Maximum is ${schema.maximum}`});
    if (schema.exclusiveMinimum!==undefined&&value<=schema.exclusiveMinimum) errors.push({path,code:"EXCLUSIVE_MINIMUM",message:`Must be greater than ${schema.exclusiveMinimum}`});
    if (schema.exclusiveMaximum!==undefined&&value>=schema.exclusiveMaximum) errors.push({path,code:"EXCLUSIVE_MAXIMUM",message:`Must be less than ${schema.exclusiveMaximum}`});
  }
  if (Array.isArray(value)) {
    if (schema.minItems!==undefined&&value.length<schema.minItems) errors.push({path,code:"MIN_ITEMS",message:`Minimum items is ${schema.minItems}`});
    if (schema.maxItems!==undefined&&value.length>schema.maxItems) errors.push({path,code:"MAX_ITEMS",message:`Maximum items is ${schema.maxItems}`});
    if (schema.uniqueItems) {
      const keys=value.map(v=>JSON.stringify(v));
      if (new Set(keys).size!==keys.length) errors.push({path,code:"UNIQUE_ITEMS",message:"Array items must be unique"});
    }
    if (schema.items) value.forEach((item,i)=>validateSchema(item,schema.items,root,`${path}[${i}]`,errors));
  }
  if (value!==null&&typeof value==="object"&&!Array.isArray(value)) {
    for (const req of schema.required||[]) if (!Object.prototype.hasOwnProperty.call(value,req)) errors.push({path,code:"REQUIRED",message:`Missing required property: ${req}`});
    const props=schema.properties||{};
    for (const [key,v] of Object.entries(value)) {
      if (Object.prototype.hasOwnProperty.call(props,key)) validateSchema(v,props[key],root,`${path}.${key}`,errors);
      else if (schema.additionalProperties===false) errors.push({path:`${path}.${key}`,code:"ADDITIONAL_PROPERTY",message:"Additional property is not allowed"});
      else if (schema.additionalProperties&&typeof schema.additionalProperties==="object") validateSchema(v,schema.additionalProperties,root,`${path}.${key}`,errors);
    }
  }
  return errors;
}
module.exports={validateSchema};
