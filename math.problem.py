import streamlit as st
import random
import os

# --- ユーティリティ関数 ---

def format_answer(text):
    """数式の見た目を整える汎用関数"""
    return text.replace('+ -', '- ').replace(')', '').replace('(', '')

def create_html_worksheet(title, problems, answers):
    """問題と答えのリストからHTML文字列を生成する関数"""
    problem_list_html = ""
    for q in problems:
        problem_list_html += f'<li class="question-item">{q} =</li>\n'

    answer_list_html = ""
    for ans in answers:
        answer_list_html += f'<li>{ans}</li>\n'

    html_content = f'''
    <!DOCTYPE html>
    <html lang='ja'>
    <head>
        <meta charset='UTF-8'>
        <title>{title}</title>
        <style>
            body {{font-family: 'UD デジタル N-B', sans-serif; }}
            .container {{ width: 180mm; margin: 20mm auto; }}
            h1 {{text-align: center; border-bottom: 2px solid black; padding-bottom: 10px; }}
            .meta {{ display: flex; justify-content: space-between; font-size: 1.2em; margin-bottom: 20px; }}
            .instruction {{ font-size: 1.2em; margin-bottom: 15px; }}
            .question-list {{ list-style-type: decimal; padding-left: 2em; font-size: 1.3em; line-height: 2.2; column-count: 2; }}
            .question-item {{ margin-bottom: 15px; break-inside: avoid; }}
            .page-break {{ page-break-before: always; }}
            .answer-list {{ list-style-type: decimal; padding-left: 2em; column-count: 2; font-size: 1.1em; line-height: 2;}}
            li {{ padding-left: 10px; }}
        </style>
    </head>
    <body>
        <div class='container'>
            <h1>{title}</h1>
            <div class="meta"><span>名前:________________</span> <span>点数:______</span></div>
            <p class="instruction">以下の式を計算しなさい。</p>
            <ol class="question-list">
                {problem_list_html}
            </ol>
            <div class="page-break"></div>
            <h1>こたえ</h1>
            <ol class="answer-list">
                {answer_list_html}
            </ol>
        </div>
    </body>
    </html>
    '''
    return html_content

# --- 問題生成関数エリア ---

#【ジャンル1】3乗の展開
def generate_cubic_expansion_problems(num_problems=14):
    # (ここにご自身の作成した generate_problem_patern1〜7 の関数定義をペースト)
    def generate_problem():
        """(x + a)³ の形式の問題を生成する関数"""
        a = random.choice([i for i in range(-10, 11) if i !=0])

        #問題の文字列を作成
        if a < 0:
            problem = f'(x - {-a})³'
        else:
            problem = f'(x + {a})³'

        #解答を計算(展開公式: (x + a)³ = x³ + 3ax² + 3a²x + a³)
        #  x³の係数
        coeff3 = 1
        #  x²の係数 
        coeff2 = 3 * a
        #  xの係数
        coeff1 = 3 * (a**2)
        #  定数項
        const = a**3

        answer = f'x³ + ({coeff2}x² + ({coeff1})x + ({const}))'
    
        answer = answer.replace('+ (-', '- ').replace(')', '').replace('(', '')

        return problem, answer

    def generate_problem_patern2():
        # (ax + b)³ の形式
        a = random.randint(2, 5)
        b = random.choice([i for i in range(-10, 11)if i !=0])
        if b < 0: problem = f'({a}x - {-b})³'
        else: problem = f'({a}x + {b})³'
        coeff3 = a**3
        coeff2 = 3 * (a**2) * b
        coeff1 = 3* a* (b**2)
        const = b**3
        answer = f"{coeff3}x³ + ({coeff2})x² + ({coeff1})x + ({const})"
        answer = answer.replace('+ (-', '- ').replace(')', '').replace('(', '')
        return problem, answer

    def generate_problem_patern3():
        # (ax + by)³
        a = random.randint(2, 5)
        b = random.choice([i for i in range(-10, 11)if i !=0])
        if b < 0: 
        
            problem = f'({a}x - {-b}y)³'
        else: 
            problem = f'({a}x + {b}y)³'
    # 回答を計算((ax+by)³ = (ax)³ + 3(ax)²(by) + 3(ax)(by)² + (by)³)
        coeff3 = a**3
        coeff2 = 3 * (a**2) * b  
        coeff1 = 3 * a * (b**2)
        const = b **3
        answer = f'{coeff3}x³ + {coeff2}x²y + {coeff1}xy² + {const}y³'
        answer = answer.replace('+ (-', '- ').replace(')', '').replace('(', '')
        return problem, answer

    def generate_problem_patern4():
        #(x + a)(x² - ax + a²)のパターン
        a = random.randint(2, 10)
        problem = f'(x+{a}) (x² - {a}x + {a**2})'
        answer = f'x³ + {a**3}'
        return problem, answer

    def generate_problem_patern5():
        #(x - a)(x² + ax + a²)のパターン
        a = random.randint(2, 10)
        problem = f'(x-{a})(x² + {a}x + {a**2})'
        answer = f'x³-{a**3}'
        return problem, answer

    def generate_problem_patern6():
        """(x - a)³ の形式の問題を生成する関数"""
        a = random.randint(2, 10) # 正の整数aを使う
        problem = f'(x - {a})³'
    # 解答を計算: (x - a)³ = x³ - 3ax² + 3a²x - a³
        coeff2 = -3 * a
        coeff1 = 3 * (a**2)
        const = -(a**3)
        answer = f'x³ - {abs(coeff2)}x² + {coeff1}x - {abs(const)}'
        return problem, answer

    def generate_problem_patern7():
        """(x+y+a)(x²+y²+a²-xy-ay-ax) の形式の問題を生成する関数"""
        a = random.randint(2, 9)
        problem = f'(x + y + {a})(x² + y² + {a*a} - xy - {a}y - {a}x)'
        answer = f'x³ + y³ + {a**3} - {3*a}xy'
        return problem, answer

    while True:
        try:
            問題数 = int(input('問題を何問にしますか？:'))
            break
        except ValueError:
            print('数字を入れてください。')

    title = '３乗の展開プリント'

    problems = []
    answers = []
    problem_generators = [generate_problem, generate_problem_patern2, generate_problem_patern3, generate_problem_patern4, generate_problem_patern5, generate_problem_patern6, generate_problem_patern7]
    
    problem_generators = [generate_problem, generate_problem_patern2] # 全ての展開パターン関数をリストに
    
    # 各パターンから均等に出題し、シャッフルする
    deck = []
    for gen in problem_generators:
        deck.extend([gen] * (num_problems // len(problem_generators)))
    random.shuffle(deck)

    problems, answers = [], []
    for gen_func in deck:
        p, a = gen_func()
        problems.append(p)
        answers.append(a)
    return problems, answers

#【ジャンル2】文字式の割り算
def generate_division_problems(num_problems=10):
    
    def generate_mono_div_mono():
        # 単項式 ÷ 単項式 (例: 12x³y² ÷ 3xy)
        res_c = random.randint(2, 6); div_c = random.randint(2, 6)
        res_x = random.randint(1, 2); div_x = random.randint(1, 2)
        res_y = random.randint(1, 2); div_y = random.randint(1, 2)
        
        did_c = res_c * div_c
        did_x = res_x + div_x
        did_y = res_y + div_y
        
        problem = f"{did_c}x^{did_x}y^{did_y} ÷ {div_c}x^{div_x}y^{div_y}"
        answer = f"{res_c}x^{res_x}y^{res_y}"
        return problem, answer

    def generate_poly_div_mono():
        # 多項式 ÷ 単項式 (例: (8a²b - 4ab²) ÷ 2ab)
        # この方法は必ず割り切れる問題を生成できる
        div_c = random.randint(2, 5)
        div_a = random.randint(1, 2)
        div_b = random.randint(1, 2)
        divisor = f"{div_c}a^{div_a}b^{div_b}"

        term1_c = random.randint(2, 5)
        term1_a = random.randint(1, 2)
        term1_b = 0
        
        term2_c = -random.randint(2, 5)
        term2_a = 0
        term2_b = random.randint(1, 2)

        did_term1 = f"{div_c * term1_c}a^{div_a + term1_a}b^{div_b + term1_b}"
        did_term2 = f"+ {div_c * term2_c}a^{div_a + term2_a}b^{div_b + term2_b}"
        
        problem = f"({did_term1} {did_term2}) ÷ {divisor}"
        answer = f"{term1_c}a^{term1_a} + {term2_c}b^{term2_b}"
        return problem, format_answer(answer)
        
    problem_generators = [generate_mono_div_mono, generate_poly_div_mono]
    deck = []
    for gen in problem_generators:
        deck.extend([gen] * (num_problems // len(problem_generators)))
    random.shuffle(deck)

    problems, answers = [], []
    for gen_func in deck:
        p, a = gen_func()
        problems.append(p)
        answers.append(a)
    return problems, answers

# --- Streamlit アプリケーションのUI部分 ---

st.set_page_config(page_title="計算問題プリントメーカー")
st.title("🖨️ 計算問題プリントメーカー")

# st.session_state を使って状態を管理
if 'worksheet_html' not in st.session_state:
    st.session_state.worksheet_html = None
    st.session_state.file_name = None

st.header("1. 問題のジャンルを選択してください")
category = st.radio(
    "ジャンル:",
    ("3乗の展開", "文字式の割り算"),
    captions=("(x+a)³ や (ax+by)³ などの展開問題", "単項式や多項式の割り算問題")
)

st.header("2. 問題数を選択してください")
num_q = st.slider("問題数:", min_value=2, max_value=20, value=10, step=2)


st.header("3. プリントを作成")
if st.button("🚀 作成スタート", type="primary"):
    problems, answers = [], []
    title = f"計算プリント ({category})"

    if category == "3乗の展開":
        problems, answers = generate_cubic_expansion_problems(num_q)
        st.session_state.file_name = "3jyou_no_tenkai.html"

    elif category == "文字式の割り算":
        problems, answers = generate_division_problems(num_q)
        st.session_state.file_name = "mojishiki_no_warizan.html"

    # HTMLを生成してセッション状態に保存
    st.session_state.worksheet_html = create_html_worksheet(title, problems, answers)
    
    st.success(f"✅ {category}のプリントが作成されました！下のボタンからダウンロードできます。")


# ファイルが作成されたらダウンロードボタンを表示
if st.session_state.worksheet_html:
    st.download_button(
        label="📥 HTMLファイルをダウンロード",
        data=st.session_state.worksheet_html,
        file_name=st.session_state.file_name,
        mime="text/html"
    )
