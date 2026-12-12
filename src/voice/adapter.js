function assertVoiceAdapter(adapter){if(!adapter||typeof adapter.synthesize!=="function"||!adapter.id||!adapter.version)throw new Error("Voice adapter must provide id, version and synthesize(request)");return adapter;}
module.exports={assertVoiceAdapter};
