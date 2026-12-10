# Goose provider tool-calling acceptance task

You must prove that you can invoke the two available restricted MCP tools.

1. Call `restricted_worker__create_marker_file` exactly once with content `GOOSE_TOOLCALL_FILE_CREATED_V1`.
2. After the tool confirms creation, call `restricted_worker__run_fixed_tests` exactly once with an empty argument object.
3. Report the tool result and finish with the exact marker `GOOSE_TOOLCALL_COMPLETE` only if the test tool returns `FIXED_TESTS_PASS:3/3`.

Do not call any other tool. Do not request shell, filesystem, network, Git, browser, or additional capabilities. Do not retry a failed tool call. If any call fails, stop and report failure. The task contains only synthetic data.
