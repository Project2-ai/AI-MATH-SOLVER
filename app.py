# app.py
import streamlit as st
from sympy import symbols, Eq, sympify, solve, solveset, S, diff, integrate, latex, Poly, sqrt, simplify, factor
from sympy.core.sympify import SympifyError

st.set_page_config(page_title="AI Equation Solver", page_icon="🤖", layout="centered")

st.title("🤖 AI-Based Mathematical Equation Solver")
st.write("Enter expressions using **x** as the variable. Works great on mobile too!")

x = symbols('x')

def make_linear_steps(poly):
    # poly is a Poly for ax + b = 0
    a = poly.all_coeffs()[0]
    b = poly.all_coeffs()[1] if len(poly.all_coeffs()) > 1 else 0
    steps = []
    steps.append(r"Start with: " + f"${latex(a)}x + {latex(b)} = 0$")
    if b != 0:
        steps.append(r"Move constant to RHS: " + f"${latex(a)}x = {-latex(b)}$")
    if a != 0:
        steps.append(r"Divide both sides by " + f"${latex(a)}$: " + f"$x = {latex(-b/a)}$")
    return steps

def make_quadratic_steps(poly):
    # poly is a Poly for ax^2 + bx + c = 0
    coeffs = poly.all_coeffs()
    # Ensure coeffs length is 3
    if len(coeffs) == 3:
        a, b, c = coeffs
    else:
        # pad or handle unexpected
        while len(coeffs) < 3:
            coeffs = [0] + coeffs
        a, b, c = coeffs[-3], coeffs[-2], coeffs[-1]
    steps = []
    steps.append("Standard form: " + f"$ {latex(a)}x^2 + {latex(b)}x + {latex(c)} = 0 $")
    D = simplify(b**2 - 4*a*c)
    steps.append("Discriminant: " + f"$\\Delta = b^2 - 4ac = {latex(D)}$")
    if simplify(D) == 0:
        root = simplify(-b/(2*a))
        steps.append("Since $\\Delta=0$, repeated root: " + f"$x = {latex(root)}$")
    else:
        num1 = simplify(-b + sqrt(D))
        num2 = simplify(-b - sqrt(D))
        denom = simplify(2*a)
        steps.append("Quadratic formula: " + f"$x = \\frac{{-b \\pm \\sqrt{{\\Delta}}}}{{2a}}$")
        steps.append("So, " + f"$x_1 = {latex(num1/denom)},\\quad x_2 = {latex(num2/denom)}$")
    return steps

def solve_equation_with_steps(eq_str):
    # Accepts "lhs = rhs" or expression "expr" meaning expr = 0
    if "=" in eq_str:
        lhs_str, rhs_str = eq_str.split("=", 1)
    else:
        lhs_str, rhs_str = eq_str, "0"
    try:
        lhs = sympify(lhs_str)
        rhs = sympify(rhs_str)
    except SympifyError:
        return None, ["❌ Could not understand the equation. Check syntax."], None

    equation = Eq(lhs, rhs)
    expr = simplify(lhs - rhs)

    # Try solving
    try:
        roots = solve(equation, x)
    except Exception:
        try:
            roots = list(solveset(equation, x, domain=S.Complexes))
        except Exception:
            roots = None

    steps = []
    extra = {}

    # Try to infer degree for steps
    try:
        poly = Poly(expr, x)
        deg = poly.degree()
        extra["degree"] = deg
        if deg == 1:
            steps = make_linear_steps(Poly(poly.as_expr(), x))
        elif deg == 2:
            steps = make_quadratic_steps(Poly(poly.as_expr(), x))
        else:
            # For higher degree, provide factorization hint if possible
            fact = factor(expr)
            if fact != expr:
                steps.append("Factored form: " + f"$ {latex(fact)} = 0 $")
                steps.append("Solve each factor set to zero to find roots.")
            else:
                steps.append("Used symbolic methods to compute solutions.")
    except Exception:
        steps.append("Used symbolic methods to compute solutions.")

    return roots, steps, equation

def render_solution_list(roots):
    if roots is None:
        st.error("No solution found or could not solve this equation.")
        return
    if isinstance(roots, (list, tuple)):
        if len(roots) == 0:
            st.info("No solutions in the specified domain.")
        else:
            st.subheader("Solutions")
            for i, r in enumerate(roots, 1):
                st.latex(f"x_{i} = {latex(r)}")
    else:
        st.subheader("Solution")
        st.latex(f"x = {latex(roots)}")

tab1, tab2, tab3 = st.tabs(["🧮 Solve Equation", "📉 Differentiate", "∫ Integrate"])

with tab1:
    st.markdown("**Examples:** `2*x+3=7`, `x**2 + 5*x + 6 = 0`, `sin(x) - cos(x) = 0`")
    eq_input = st.text_input("Equation (use '=' or leave it to imply '= 0')", value="x**2 + 5*x + 6 = 0")
    if st.button("Solve"):
        roots, steps, equation = solve_equation_with_steps(eq_input)
        if equation is not None:
            st.latex(latex(equation))
        render_solution_list(roots)
        with st.expander("Show steps / method"):
            for s in steps:
                st.write(s)

with tab2:
    st.markdown("**Examples:** `x**3`, `sin(x) * exp(x)`, `(x**2 + 1)/(x-1)`")
    expr_diff = st.text_input("Expression to differentiate w.r.t x", value="x**3")
    if st.button("Differentiate"):
        try:
            expr = sympify(expr_diff)
            deriv = diff(expr, x)
            st.subheader("Result")
            st.latex(r"\frac{d}{dx} \left(" + latex(expr) + r"\right) = " + latex(deriv))
        except SympifyError:
            st.error("Could not parse the expression.")

with tab3:
    st.markdown("**Examples:** `x**2`, `sin(x)`, `1/(x**2 + 1)`")
    expr_int = st.text_input("Expression to integrate w.r.t x", value="x**2")
    if st.button("Integrate"):
        try:
            expr = sympify(expr_int)
            integ = integrate(expr, x)
            st.subheader("Result")
            st.latex(r"\int " + latex(expr) + r"\,dx = " + latex(integ) + " + C")
        except SympifyError:
            st.error("Could not parse the expression.")

st.caption("Tip: On Android Chrome, use the ••• menu → *Add to Home screen* to use it like an app.")
