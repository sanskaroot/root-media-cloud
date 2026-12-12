const {generateStructured}=require("./adapter");
function createManualImportAdapter(imports){if(!imports||typeof imports!=="object")throw new Error("In-memory structured imports are required");return {id:"manual-import",version:"1",async generateStructured(request){const data=imports[request.task];if(!data)throw new Error("No manual structured import supplied for task "+request.task);return JSON.parse(JSON.stringify(data));}};}
module.exports={createManualImportAdapter};
