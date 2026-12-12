function assertAdapter(adapter){if(!adapter||typeof adapter.generateStructured!=="function")throw new Error("LLM adapter must implement generateStructured(request)");return adapter;}
async function generateStructured(adapter,request){assertAdapter(adapter);const result=await adapter.generateStructured(request);if(!result||typeof result!=="object"||Array.isArray(result))throw new Error("LLM adapter returned no structured object");return result;}
module.exports={assertAdapter,generateStructured};
