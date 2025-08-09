import gradio as gr
import os
from dotenv import load_dotenv
from agents.translator import translate_to_python
from agents.executor import execute_python_code
from agents.explainer import explain_python_code

load_dotenv()

def agent_pipeline(chinese_instruction):
    try:
        python_code = translate_to_python(chinese_instruction)
        
        if not python_code.strip():
            return "⚠️ Failed to translate to Python.", "", ""
        
        output = execute_python_code(python_code)
        explanation = explain_python_code(python_code)

        print(f"🔧 Debug - Python Code:\n{python_code}")
        print(f"🖥️ Output:\n{output}")
        print(f"📝 Explanation:\n{explanation}")

        return python_code, output, explanation

    except Exception as e:
        return "⚠️ Error occurred during processing.", str(e), ""

with gr.Blocks(title="Chinese to Python AI Assistant") as demo:
    gr.Markdown("## 🇨🇳 Chinese Instruction → 🐍 Python Code + Execution + Explanation")

    with gr.Row():
        chinese_input = gr.Textbox(
            label="📥 Chinese Programming Instruction",
            placeholder="Enter Chinese code instruction"
        )
        run_button = gr.Button("🚀 Run")

    with gr.Row():
        python_output = gr.Code(label="🧠 Generated Python Code", language="python")
        result_output = gr.Textbox(label="🖥️ Code Execution Output", lines=6)
        explanation_output = gr.Textbox(label="📝 Code Explanation", lines=6)

    run_button.click(
        fn=agent_pipeline,
        inputs=chinese_input,
        outputs=[python_output, result_output, explanation_output]
    )

demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
