import time
import gradio as gr
from main import chat_with_gpt35

#Helper functions
def add_timestamp(chat_history):
    formatted_history = []
    for user, bot in chat_history:
        timestamp = time.strftime("%H:%M:%S")
        formatted_history.append(
            (f"{user} <span style='font-size:0.7em; color:gray;'>[{timestamp}]</span>",
             f"{bot} <span style='font-size:0.7em; color:gray;'>[{timestamp}]</span>")
        )
    return formatted_history


def chat_with_typing(user_message, chat_history):
    chat_history = chat_history or []
    chat_history.append((user_message, "<span style='font-size:0.8em; color:gray;'>Bot is typing...</span>"))
    yield chat_history, chat_history
    chat_history.pop()
    chat_history, _ = chat_with_gpt35(user_message, chat_history)
    formatted_history = add_timestamp(chat_history)
    yield formatted_history, formatted_history


def clear_chat():
    return [], []


#CSS + JS for fullscreen + auto-scroll + GitHub link
custom_css = """
body, html { height: 100%; margin: 0; }
.gradio-container { height: 100vh; display: flex; flex-direction: column; }
#chatbot { flex-grow: 1; overflow-y: auto; padding: 10px; }
.chatbot-message { padding: 8px; border-radius: 8px; margin: 4px 0; }
.dark-mode { background-color: #121212; color: white; }
.dark-mode .chatbot-message { background-color: #1e1e1e; color: white; }
#input-row { margin-top: auto; display: flex; gap: 5px; padding: 5px; }
#input-row textarea { flex-grow: 1; resize: none; padding: 8px; }
/* GitHub link at top-right */
#github-link {
    position: fixed;
    top: 10px;
    right: 10px;
    font-size: 1.2em;
    font-weight: bold;
    color: gray;
    text-decoration: none;
}
#github-link:hover { color: #4078c0; }
"""

auto_scroll_js = """
<script>
function scrollChat() {
    const chat = document.getElementById('chatbot');
    if(chat) { chat.scrollTop = chat.scrollHeight; }
}
setInterval(scrollChat, 100);
</script>
"""

#Build GUI
with gr.Blocks(css=custom_css) as demo:
    # Inject auto-scroll JS
    gr.HTML(auto_scroll_js)

    # Main header
    gr.Markdown("## 💬 GPT-3.5 Chatbot", elem_id="header")

    # Chatbot area
    chatbot_ui = gr.Chatbot(elem_id="chatbot", elem_classes="dark-mode", show_label=False)

    # Input + buttons row
    with gr.Row(elem_id="input-row"):
        message = gr.Textbox(placeholder="Type your message here...", show_label=False)
        submit = gr.Button("Send", scale=1)
        clear = gr.Button("Clear Chat", scale=1)

    # GitHub link at top-right
    gr.HTML('<a id="github-link" href="https://github.com/adam-elh" target="_blank">GitHub</a>')

    # Button actions
    submit.click(chat_with_typing, inputs=[message, chatbot_ui], outputs=[chatbot_ui, chatbot_ui])
    message.submit(chat_with_typing, inputs=[message, chatbot_ui], outputs=[chatbot_ui, chatbot_ui])
    clear.click(clear_chat, outputs=[chatbot_ui, chatbot_ui])

#Launch with sharable link
demo.launch(share=True)

#Toggle light/dark mode
is_dark_mode = [True]

def toggle_theme():
    is_dark_mode[0] = not is_dark_mode[0]
    return gr.update(elem_classes="dark-mode" if is_dark_mode[0] else "light-mode")

#CSS for fullscreen + themes
custom_css = """
body, html { height: 100%; margin: 0; }
.gradio-container { height: 100vh; display: flex; flex-direction: column; }
#chatbot { flex-grow: 1; overflow-y: auto; padding: 10px; }
.chatbot-message { padding: 8px; border-radius: 8px; margin: 4px 0; }
.dark-mode { background-color: #121212; color: white; }
.dark-mode .chatbot-message { background-color: #1e1e1e; color: white; }
.light-mode { background-color: white; color: black; }
.light-mode .chatbot-message { background-color: #f0f0f0; color: black; }
#input-row { margin-top: auto; display: flex; gap: 5px; padding: 5px; }
#input-row textarea { flex-grow: 1; resize: none; padding: 8px; }
"""

#GUI
with gr.Blocks(css=custom_css) as demo:
    gr.Markdown("## 💬 GPT-3.5 Chatbot", elem_id="header")

    #Chatbot area
    chatbot_ui = gr.Chatbot(elem_id="chatbot", elem_classes="dark-mode", show_label=False)

    #Input + buttons row
    with gr.Row(elem_id="input-row"):
        message = gr.Textbox(placeholder="Type your message here...", show_label=False)
        submit = gr.Button("Send", scale=1)
        clear = gr.Button("Clear Chat", scale=1)

    theme_button = gr.Button("Toggle Light/Dark Mode", scale=1)

    #Actions
    submit.click(chat_with_typing, inputs=[message, chatbot_ui], outputs=[chatbot_ui, chatbot_ui])
    message.submit(chat_with_typing, inputs=[message, chatbot_ui], outputs=[chatbot_ui, chatbot_ui])
    clear.click(clear_chat, outputs=[chatbot_ui, chatbot_ui])
    theme_button.click(toggle_theme, outputs=[chatbot_ui])

demo.launch()
