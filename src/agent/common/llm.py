from dotenv import load_dotenv
from langchain_deepseek import ChatDeepSeek

load_dotenv()


model = ChatDeepSeek(
    model="deepseek-flash",
    temperature=0,
    extra_body={"thinking": {"type": "disabled"}},  # 关闭思考模式
)
