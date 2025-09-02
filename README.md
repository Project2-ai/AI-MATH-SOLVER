# 🤖 AI-Based Mathematical Equation Solver (Streamlit)

A mobile-friendly web app that solves equations, differentiates, and integrates using Python **SymPy** and **Streamlit**.

## ✨ Features
- Solve equations (linear, quadratic, and more)
- Show **step-by-step** method for linear & quadratic
- Differentiate and integrate expressions
- Beautiful LaTeX rendering
- Works smoothly on mobile; add to home screen to use like an app

## 🛠️ Setup (Local)
1. Install Python 3.9+
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```
4. Open the URL shown in terminal (usually http://localhost:8501) on your phone too (same Wi‑Fi).

## ☁️ Free Hosting (Streamlit Community Cloud)
1. Push this folder to a GitHub repository.
2. Go to https://share.streamlit.io
3. Connect your repo and choose **app.py** as the entry point.
4. After deploy, open the link on your phone and **Add to Home screen** for an app-like experience.

## 🧪 Examples
- Equation: `x**2 + 5*x + 6 = 0`
- Differentiate: `x**3`
- Integrate: `sin(x)`

## 📱 Mobile Tips
- Use **Android Chrome → ⋮ → Add to Home screen** to make a quick-launch icon.
- The UI is optimized for single-column mobile screens.

## 🧑‍🎓 Credits
- Built with [Streamlit](https://streamlit.io) and [SymPy](https://www.sympy.org).
