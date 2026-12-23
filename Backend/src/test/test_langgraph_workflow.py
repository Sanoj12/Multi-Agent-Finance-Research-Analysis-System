from src.graph.workflow import graph


def test_fundamental_query():


    result = graph.invoke({
        "user_query":"what is the toal revenue of TCS?",
        "ticker":"TCS",
        "router":None,
        "fundamental_data":None,
        "technical_data":None
    })


    print(result)


def test_both_workflow():

    state= {
        "user_query":("Analyse TCS financial health and "
                  "stock performance using fundamental "
            "and technical data." 
        ),

        "ticker":"TCS",
        "route":None,
        "fundamental_data":None,
        "technical_data":None
    }
    result_both = graph.invoke(
                      state,
                      config={
                          "run_name":"TCS fundamental analysis",
                          "tags":["finance","fundamental"],
                          "metadata":{
                              "ticker":"TCS",
                              "analysis_type":"fundamental"
                          }
                      }
                   )
    print(result_both)


#test_fundamental_query()
test_both_workflow()
