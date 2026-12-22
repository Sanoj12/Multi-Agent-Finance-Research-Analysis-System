from src.guardrails.rule_based_guardrails import RuleBasedGuardrail

rule_guardrail =RuleBasedGuardrail()


query=[
    "",
    " ",
    "analyze reliance financial statements",
    "what is api"
]

for query in query:

    result = rule_guardrail.validate(query)

    print("query:", query)
    print("result:",result)