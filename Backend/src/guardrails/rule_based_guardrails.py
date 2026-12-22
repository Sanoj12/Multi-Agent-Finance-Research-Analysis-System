from src.data_collection.logging_config import logger


class RuleBasedGuardrail:

     def __init__(self):
          self.max_query_length = 1500

     def validate(self,query:str):

          try:
               if not query or not query.strip():

                    return {
                         "status":"REJECT",
                         "reason":"empty input",
                         "message":"Please enter a question"
                    }

               query = query.strip()


               if len(query) > self.max_query_length:

                    return{
                         "status":"REJECT",
                         "reason":"input too long",
                         "message":"your question  is too long"
                    }

          except Exception as e:

               logger.exception("rule based guardrail check failed")