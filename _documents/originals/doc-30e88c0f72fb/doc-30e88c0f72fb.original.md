Bytedance Copy Page Bytedance Seedance 2.5 Draft POST /api/v1/jobs/createTask Try it Run in Apidog Run in Apidog Query Task Status # After submitting a task, use the unified query endpoint to check progress and retrieve results: Get Task Details Learn how to query task status and retrieve generation results In production environments, it is recommended to use the callBackUrl parameter to receive automatic notifications upon completion, rather than polling the status API. Market Overview Explore all available models Common API Check credits and account usage Callbacks videoTaskCompleted POST {request.body#/callBackUrl} Request Authorization Bearer Token Provide your bearer token in the Authorization header when making requests to protected resources. Example : Authorization: Bearer ******************** or Body Params application/json Required Generate Code Examples Responses 🟢 200 application/json Request successful Body application/json Generate Code Request Request Example Shell JavaScript Java Swift cURL cURL-Windows Httpie wget PowerShell curl --location 'https://api.kie.ai/api/v1/jobs/createTask' \ --header 'Authorization: Bearer <token>' \ --header 'Content-Type: application/json' \ --data '{
    "model": "bytedance/seedance-2-5-draft",
    "callBackUrl": "https://your-domain.com/api/callback",
    "input": {
        "draft_task_id": "37",
        "resolution": "1080p",
        "output_format": "mov",
        "nsfw_checker": true
    }
}' Response Response Example { "code" : 200 , "msg" : "success" , "data" : { "taskId" : "task_bytedance_1765186743319" } }
