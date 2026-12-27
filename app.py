import gradio as gr

from chatbot import ask_openai

def chat(user_message, history):
    bot_reply = ask_openai(user_message, history)
    history.append((user_message, bot_reply))
    text_box_msg = ""
    return history, history, text_box_msg


with gr.Blocks() as demo:
    gr.Markdown("# HR Assistant")

    chatbot = gr.Chatbot()
    msg = gr.Textbox(label="Type your message here:")
    # clear = gr.Button("Clear")

    msg.submit(chat, [msg, chatbot], [chatbot, chatbot, msg])


demo.launch()
