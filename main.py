# main.py

import os
from agents.translator import translate_to_python
from dotenv import load_dotenv

load_dotenv()  # Load GROQ_API_KEY

def main():
    print("🧠 中文到Python代码转换器")
    while True:
        instruction = input("\n📥 输入中文编程指令 (输入 'exit' 退出):\n> ")
        if instruction.lower() == "exit":
            break

        try:
            python_code = translate_to_python(instruction)
            print("\n✅ Python 代码输出:\n")
            print(python_code)
        except Exception as e:
            print(f"❌ 出错了: {e}")

if __name__ == "__main__":
    main()
