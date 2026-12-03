from datetime import datetime
import random  # ランダムデータ作成のためのライブラリ
from flask import Flask, request, render_template

app = Flask(__name__)

URANAI_TABLE = [5, 1, 3, 2, 4]
URANAI_MESSAGES = {
    1: "今日は慎重に行動すると良さそうです。無理せず基礎を固めましょう。",
    2: "小さなチャンスが隠れています。周りの声や変化によく目を向けてみてください。",
    3: "まずまずの運気です。自分のペースを守れば着実に進めそうです。",
    4: "好調な流れが来ています。気になっていることに挑戦してみるのもおすすめです。",
    5: "大吉レベルの高い運気です！思い切った行動が良い結果につながりそうです。",
}


# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():
    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # 接待モードのチェックボックス
    is_settai = bool(request.form.get("is_settai"))

    # リストの中からランダムに選ぶ
    cpu = random.choice(["rock", "scissor", "paper"])

    # 接待モードON時はプレイヤーの手に合わせてCPUが必ず負ける手にする
    if is_settai:
        if hand is None:
            hand = "rock"
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"

    is_win = False

    # じゃんけん処理
    if hand is None:
        result_message = "後出しはダメです。"
    elif hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu,
        is_win=is_win,
    )


# 4. 占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


# 5. 占いデータ送信先と占い結果表示画面
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    birthday_str = (request.form.get("birthday") or "").strip()
    name = (request.form.get("name") or "").strip()

    if not birthday_str or not name:
        return render_template(
            'uranai_play.html',
            name=name or "未入力",
            birthday=birthday_str or "未入力",
            rank=1,
            message="入力不備で占えませんでした",
        )

    try:
        birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
    except ValueError:
        return render_template(
            'uranai_play.html',
            name=name,
            birthday=birthday_str,
            rank=1,
            message="入力不備で占えませんでした",
        )

    today_int = int(datetime.now().strftime("%Y%m%d"))
    birth_int = int(birth_date.strftime("%Y%m%d"))
    diff_abs = abs(today_int - birth_int)
    score = diff_abs * len(name)
    rank = URANAI_TABLE[score % 5]
    message = URANAI_MESSAGES[rank]

    return render_template(
        'uranai_play.html',
        name=name,
        birthday=birthday_str,
        rank=rank,
        message=message,
    )


if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)