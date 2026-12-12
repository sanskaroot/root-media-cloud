const fs=require("node:fs");const path=require("node:path");
const {validateSchema}=require("./schema-validator");const {validateInvariants}=require("./validate-invariants");
function validateFilm(film,root=process.cwd()){
 const schema=JSON.parse(fs.readFileSync(path.join(root,"schema","film.schema.json"),"utf8"));
 const errors=validateSchema(film,schema,schema,"$",[]);
 errors.push(...validateInvariants(film,root));return errors;
}
if(require.main===module){
 const file=process.argv[2];if(!file){console.error("Usage: node src/film/validate-film.js <film.json>");process.exit(2);}
 try{const film=JSON.parse(fs.readFileSync(file,"utf8"));const errors=validateFilm(film);console.log(JSON.stringify({valid:errors.length===0,errors},null,2));if(errors.length)process.exit(1);}
 catch(e){console.error(JSON.stringify({valid:false,error:e.message},null,2));process.exit(1);}
}
module.exports={validateFilm};
