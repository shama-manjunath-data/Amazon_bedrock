import boto3
import json

#Create client connection with bedrock
client_sme = boto3.client('bedrock-runtime')

def lambda_handler(event, context):

    #Store the input in a variable
    user_input = event['prompt']
    print(user_input)

    #Get request syntax details from documentation - (Inference, user & system prompt, schema version) & body should be json object - use json.dumps for body & print response
    
    # Define your system prompt(s).
    system_prompt = [
                {
                    "text": "Act as a wind turbine manufacturing assistant. Summarize the logs in 5 lines"
                }
    ]

    # Define one or more messages using the "user" and "assistant" roles.
    message_prompt = [{"role": "user", "content": [{"text": user_input}]}]

    # Configure the inference parameters.
    inf_params = {"maxTokens": 2500, "topP": 0.9, "topK": 20, "temperature": 0.7}

    request_body = {
        "schemaVersion": "messages-v1",
        "messages": message_prompt,
        "system": system_prompt,
        "inferenceConfig": inf_params,
    }
    
    response = client_sme.invoke_model(
        body=json.dumps(request_body),
        contentType='application/json',
        accept='application/json',
        modelId='amazon.nova-pro-v1:0',
        trace='ENABLED',
        #guardrailIdentifier='string',
        #guardrailVersion='string',
        performanceConfigLatency='standard',
    )

    response_dict = json.loads(response.get('body').read())
    
    #5 Extract the text from the dictionary
    final_response = response_dict['output']['message']['content'][0]['text']

    return {
        'statusCode': 200,
        'body': json.dumps(final_response)
    }
