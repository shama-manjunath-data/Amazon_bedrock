**Architecture for the Use Case – PoC to Production**
 
1. AWS GenAI Service – Amazon Bedrock
2. Foundation Model – Amazon Nova Pro
3. Compute Layer – AWS Lambda
4. API Layer – AWS API Gateway

Boto3 Invocation Types
• Full Invocation (invoke_model) - Returns the full model response in a single payload
• Streaming Invocation (invoke_model_with_response_stream) - Streams the 
model’s response incrementally.
• Converse API – A unified API for handling interaction with foundation models.

**AWS Lambda & Amazon Bedrock**
1. Create an AWS Lambda Function : sme_assistant 
2. Update the IAM Role and Increase timeout limit
3. Code for Bedrock invocation from AWS Lambda Function
4. Deploy and Configure Test Event { "prompt": “What is Amazon Bedrock"}

**API Gateway & Lambda**
1. Create a REST API from API Gateway
   Resource – sme_assistant
   Method - POST
2. API Gateway - Integration Request
   application/json { "prompt": $input.json('$.prompt') }
3. Deploy the API to a Stage
4. Test using API Gateway Console

**Deploying a Front-End**
Check Python and Pip version                         python - - version 
                                                     pip - - version
Windows Policy 
(Only needed if PowerShell blocks script activation) Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Create and Activate Python Virtual Environment       python -m venv venv
                                                     .\venv\Scripts\Activate.ps1
Install Streamlit directly or via Requirements       pip install streamlit
Run Streamlit                                        streamlit run app.py (streamlit file name)


