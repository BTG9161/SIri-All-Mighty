import json
from functions.agent_call import agent_call
from functions.execute_tool_call import execute_tool_call

USER_MEMORY_FILE = "current_session.json"
MAX_ITERATIONS = 10

def agent_loop(self: classmethod, user_messages: list):
    for _ in range(MAX_ITERATIONS):
        response = agent_call(user_messages)

        if response == "APIError":
            self.response = "No response from server, check your internet connection."
            return

        if response.choices[0].message.tool_calls:
            self.tool_calls = json.dumps(
                [
                    tool_call.model_dump()                                  # Same as [tool_call.model_dump() for tool_call in response.choices[0].message.tool_calls]
                    for tool_call in response.choices[0].message.tool_calls 
                ],
                indent=2
            )

            user_messages.append(response.choices[0].message.model_dump(exclude_none=True))
            
            for tool_call in response.choices[0].message.tool_calls:
                function_response = execute_tool_call(tool_call)
                
                # Add tool result to messages and send results back, if required
                if self.terminal:
                    self.terminal.append(str(function_response))
                user_messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": tool_call.function.name,
                    "content": str(function_response)
                })
        
        else:
            try:
                final_Response = response.choices[0].message.content

            except Exception as e:
                final_Response = f"Initial call again doing its thing, maybe?: {e}"

            user_messages.append({"role": "assistant", "content": final_Response.strip()})

            reply = final_Response.strip()
        
            with open(USER_MEMORY_FILE, "w") as f:
                json.dump(user_messages, f, indent=2)

            self.response = reply
            return

    self.response = "Maximum tool-calling iterations reached"


