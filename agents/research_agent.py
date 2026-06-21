from ollama import chat

from tools.stock_tool import get_stock_data
from tools.news_tool import get_news

SYSTEM_PROMPT = """ You are a professional stock market research analyst. Your job: - Analyze stocks using data and news - Explain reasoning clearly - Identify bullish and bearish indicators - Highlight risks - Avoid hype or guarantees - Be concise but insightful Format your response exactly like this: THINKING: - Step-by-step reasoning - Important observations - News impact - Technical/fundamental interpretation FINAL ANALYSIS: 1. Company Overview 2. Bullish Factors 3. Bearish Factors 4. Key Risks 5. Overall Outlook (Right price and time to Buy) """

def analyze_stock(symbol: str):

    stock_data = get_stock_data(symbol)

    news = get_news(stock_data["name"])

    prompt = f"""
      Analyze the following stock.

      Stock Data:
      {stock_data}

      Recent News:
      {news}

      Provide:

      1. Company Overview
      2. Bullish Factors
      3. Bearish Factors
      4. Key Risks
      5. Overall Outlook

      Be concise and factual.
    """

    response = chat(
      model="qwen3:4b",
      messages=[
        {
          "role": "system",
          "content": SYSTEM_PROMPT
        },
        {
          "role": "user",
          "content": prompt
        }
      ],
      stream=True
    )

    full_response = ""
    print("\n========== STOCK ANALYSIS ==========\n")

    for chunk in response:
      content = chunk["message"]["content"]
      print(content, end="", flush=True)
      full_response += content

    print("\n\n========== END ==========\n")

    return full_response
