# **HR Assistant**
The project aims to create a conversational chatbot that responds to user inquiries using PDF document information. It requires proficiency in extracting and converting text into numerical vectors, establishing an answer-finding mechanism, and designing a user-friendly chatbot interface with Gradio. Additionally, the initiative emphasizes structuring inquiries for clear communication and deploying the chatbot for practical use, guaranteeing the system's accessibility and efficiency in meeting user needs.

```
my_chatbot/
│
├── .env                   # secret keys
├── app.py                 # Main Gradio UI
├── chatbot.py             # Chat logic (OpenAI calls)
├── config.py              # API key handling & settings
├── requirements.txt       # Dependencies
└── README.md              # Project instructions
```
# **Requirements**
.env file containing and Openai api key with funds loaded
```
OPENAI_API_KEY=abc...
```

# **Set Up**
##  **Install pyenv and python**
```bash
brew update
brew install pyenv
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
echo '[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
echo 'eval "$(pyenv init - zsh)"' >> ~/.zshrc
source ~/.zshrc
pyenv install 3.11
```
##  **Activate local environment**
```bash
cd hr_assistant
pyenv local 3.11
source venv/bin/activate
pip install -r requirements.txt
```

# **Run the Chatbot**

```bash
python app.py
```

It will open in your browser automatically (usually at [http://127.0.0.1:7860](http://127.0.0.1:7860)).

![result](result.png)



