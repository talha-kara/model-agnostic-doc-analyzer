from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    provider = request.form.get('provider', 'claude')
    user_api_key = request.form.get('api_key', '')

    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(file_path)

    # ARCHITECTURAL NOTE: Multi-LLM Routing & BYOK Strategy
    # In production, provider will route to AbstractLLMService(api_key=user_api_key)
    # Providers supported: Anthropic Claude 3.5 Sonnet, OpenAI GPT-4o, Google Gemini 1.5 Pro
    
    mock_summary = (f"[{provider.upper()} MODEL - BYOK ACTIVE] "
                    f"Document '{file.filename}' successfully processed. "
                    "This system abstracted prompt engineering. Key analytical findings and executive "
                    "summary will be dynamically generated via the chosen LLM endpoint in final release.")
    
    return jsonify({
        "status": "success",
        "filename": file.filename,
        "selected_model": provider,
        "summary": mock_summary,
        "keywords": ["Model-Agnostic", "BYOK", "NLP", provider.upper()]
    })

if __name__ == '__main__':
    app.run(debug=True)