


def fundamental_prompt(user_query,fundamental_data):


    return f"""
        you are a professional finanical research analyst.

        user_query:{user_query}

        fundamental_data:{str(fundamental_data)[:6000]}

        analyze only fundamental data

        metrics:
        -revenue
        -net income
        -total assets
        -total liabilities
        -cash flow





    """



def technical_prompt(user_query,technical_data):

    return f"""
    you are a professional finanical research analyst

    user_query:{user_query}

    technical_data:{str(technical_data)[:5000]}
    
    analyze only ohlcv data

    metrics:
    -Open
    -High
    -Low
    -Close
    -Volume
    explain only stock price movements



    """


def both_prompt(user_query,fundamental_data,technical_data):

    return f"""
        you are  a professional research analayst

        user_query:{user_query}
        fundamental_data:{str(fundamental_data)[:6000]}
        technical_data:{str(technical_data)[:5000]}
        
        analyze both fundamental and technical data
    

    """


def prompt_instructions():

    return """
      prepare the financial research report 
      section1: summary

      write 4-5 sentence using simple english

      section2: financial findings

      Metric:
      Current Value:
      Previous Value:
      Change:
      Observation:

      section 3:final conclusion

      wrote a concise conclusion in 2-3 sentence
      
      rules:
      -use only the provided data
      -if data is missing,write not available
      -do not use markdown formatting
      -return only plain text only
      -do not make predictions or investment advice
      -Use Indian number format when appropriate.



    """






def get_report_prompt(user_query,route,fundamental_data=None,technical_data=None):

    if route == "fundamental":

        prompt = fundamental_prompt(
            user_query,
            fundamental_data
        )


    elif route == "technical":

        prompt = technical_prompt(
            user_query,
            technical_data
        )

    elif route == "both":

        prompt = both_prompt(
            user_query,
            fundamental_data,technical_data
        )


    else:

        raise ValueError("invalid route")


    return prompt + prompt_instructions()