from dataclasses import dataclass
from collections.abc import Callable
from pydantic import BaseModel, Field
import json

@dataclass(frozen=True)
class RegisteredTool:
    fn: Callable #the actual python function
    input_model: type[BaseModel] 
    schema: dict

class ToolRegistry:
    """
    A registry for managing and executing tools.
    
    This class provides methods to register tools with their input schemas, 
    retrieve their schemas, and execute them with validated arguments.
    """
    def __init__(self):
        self._tools: dict[str, RegisteredTool] = {}
    
    def register(self, fn: Callable, input_model: type[BaseModel]) -> None:
        """
        Register a tool with its input schema.
        """
        schema = {
            "type": "function",
            "function": {
                "name": fn.__name__, #the name of the function as a string
                "description": (fn.__doc__ or "").strip(), #pull docstring we have in our functions for more context for the agent to know if this is the right tool or not
                "parameters": input_model.model_json_schema() #model_json_schema allows you to take a class and turn it into a json schema. This is provided to the model to understand the input structure of the function
            }
        }
        #add tool schema to to tools list. _tools binded to the model during client call
        self._tools[fn.__name__] = RegisteredTool(
            fn=fn,
            input_model=input_model,
            schema=schema
        )

    #return list of each registered tool's schema. 
    def schema(self) -> list[dict]:
            return [entry.schema for entry in self._tools.values()]
    
    #
    def execute(self, name: str, raw_args_json: str) -> str:
            entry = self._tools.get(name)

            if entry is None:
                return f"Tool '{name}' not found"
            
            try: 
                validated_args = entry.input_model.model_validate_json(raw_args_json) #take in the raw arguments from the LLM and validate it against the input model

            except Exception as ValidationError:
                return f"Invalid arguments for tool {name}: {ValidationError}"

            #call function using validated args. model_dump turns the validated args back into a dictionary so we can use ** operator to unpack the dictionary into keyword arguments (key:value to key=value)
            return entry.fn(**validated_args.model_dump()) 

registry = ToolRegistry()
