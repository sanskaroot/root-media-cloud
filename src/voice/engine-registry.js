const engines=new Map();
function registerEngine(adapter){if(!adapter?.id||typeof adapter.synthesize!=="function")throw new Error("Invalid voice engine adapter");if(engines.has(adapter.id))throw new Error("Voice engine already registered: "+adapter.id);engines.set(adapter.id,adapter);}
function getEngine(id){const e=engines.get(id);if(!e)throw new Error("Unknown voice engine: "+id);return e;}
function listEngines(){return [...engines.values()].map(e=>({id:e.id,version:e.version,license:e.license,capabilities:e.capabilities||[]}));}
module.exports={registerEngine,getEngine,listEngines};
