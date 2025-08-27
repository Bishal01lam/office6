# simple_stitch_mock.py

def generate_ui(prompt):
    prompt = prompt.lower()
    html = ""
    css = ""

    if "login form" in prompt:
        html = """
<!DOCTYPE html>
<html>
<head>
    <title>Login Form</title>
    <style>
        body { font-family: Arial; background: #f0f0f0; display: flex; justify-content: center; align-items: center; height: 100vh; }
        .login-container { background: white; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px #ccc; width: 300px; }
        input[type=text], input[type=password] {
            width: 100%; padding: 10px; margin: 10px 0; border: 1px solid #ccc; border-radius: 5px;
        }
        button {
            width: 100%; padding: 10px; background: #4285F4; color: white; border: none; border-radius: 5px;
        }
    </style>
</head>
<body>
    <div class="login-container">
        <h2>Login</h2>
        <form>
            <input type="text" placeholder="Username" required><br>
            <input type="password" placeholder="Password" required><br>
            <button type="submit">Login</button>
        </form>
    </div>
</body>
</html>
"""
    else:
        html = "<p>Sorry, this prototype only supports basic login form generation for now.</p>"

    return html


# Example usage
if __name__ == "__main__":
    user_input = input("Describe your UI (e.g., 'Create a login form'): ")
    result = generate_ui(user_input)

    with open("generated_ui.html", "w", encoding="utf-8") as f:
        f.write(result)

    print("✅ UI code generated and saved as 'generated_ui.html'. Open it in your browser.")
