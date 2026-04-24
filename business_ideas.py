"""
Claude APIを活用したビジネスアイデア — 未経験者向け実装例

このファイルでは5つのビジネスアイデアそれぞれの核心機能を
実際に動くコードで示します。

前提: pip install anthropic
      環境変数 ANTHROPIC_API_KEY を設定すること
"""

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-opus-4-7"


# ─────────────────────────────────────────────
# アイデア 1: SNS・ブログ コンテンツ生成サービス
# ─────────────────────────────────────────────
# ビジネスモデル: 中小企業・個人事業主向けに月額サブスクで
#               SNS投稿文やブログ記事を自動生成する SaaS。
# 初期費用: ほぼゼロ (API利用料のみ)
# 収益ポイント: Claude API コスト < 月額料金 の差分が利益。
# ─────────────────────────────────────────────

def generate_content(topic: str, platform: str, tone: str = "親しみやすい") -> str:
    """
    指定トピック・プラットフォーム向けのコンテンツを生成する。

    Args:
        topic: 投稿したいテーマ (例: "新商品のカフェラテ")
        platform: "twitter" / "instagram" / "blog"
        tone: 文体 (例: "プロフェッショナル", "親しみやすい")
    """
    platform_guide = {
        "twitter": "140文字以内、ハッシュタグ2〜3個付き",
        "instagram": "絵文字を交え3〜5行、ハッシュタグ5〜8個付き",
        "blog": "見出し・本文・まとめを含む500〜800字の記事",
    }

    system = (
        "あなたはSNSマーケティングの専門家です。"
        "クライアントのブランドに合ったコンテンツを日本語で生成してください。"
    )

    user = (
        f"以下の条件でコンテンツを作成してください。\n"
        f"トピック: {topic}\n"
        f"プラットフォーム: {platform} ({platform_guide.get(platform, '')})\n"
        f"文体: {tone}"
    )

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return response.content[0].text


# ─────────────────────────────────────────────
# アイデア 2: 契約書・文書 要約・レビューサービス
# ─────────────────────────────────────────────
# ビジネスモデル: 士業・不動産・SaaS 企業向けに文書を即時レビューする B2B SaaS。
# 差別化: 弁護士へ依頼するより安く速い「一次チェック」を提供。
# ─────────────────────────────────────────────

def review_document(document_text: str) -> dict:
    """
    契約書や文書を要約し、注意点をリストアップする。

    Returns:
        {"summary": str, "risks": list[str], "key_points": list[str]}
    """
    import json

    system = (
        "あなたは法務レビューの専門家です。"
        "文書を分析し、JSON形式で結果を返してください。"
        "形式: {\"summary\": \"概要\", \"risks\": [\"リスク1\", ...], \"key_points\": [\"ポイント1\", ...]}"
    )

    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=[
            {
                "type": "text",
                "text": system,
                "cache_control": {"type": "ephemeral"},  # システムプロンプトをキャッシュ
            }
        ],
        messages=[
            {
                "role": "user",
                "content": f"以下の文書をレビューしてください:\n\n{document_text}",
            }
        ],
    )

    text = response.content[0].text
    try:
        # JSON部分を抽出
        start = text.find("{")
        end = text.rfind("}") + 1
        return json.loads(text[start:end])
    except (json.JSONDecodeError, ValueError):
        return {"summary": text, "risks": [], "key_points": []}


# ─────────────────────────────────────────────
# アイデア 3: カスタマーサポート チャットボット
# ─────────────────────────────────────────────
# ビジネスモデル: ECサイト・SaaS 企業向けに FAQ 対応ボットを月額提供。
# 強み: 顧客のFAQをシステムプロンプトに埋め込んでキャッシュ → コスト削減。
# ─────────────────────────────────────────────

class SupportChatbot:
    """
    FAQ知識を持つカスタマーサポートボット。
    同じ FAQ を何度も送らずキャッシュを活用してコストを抑える。
    """

    FAQ_KNOWLEDGE = """
【よくある質問と回答】

Q: 返品ポリシーは？
A: 商品到着後30日以内であれば未使用品に限り全額返金いたします。

Q: 配送にかかる日数は？
A: 通常2〜3営業日です。北海道・沖縄は追加で1〜2日かかります。

Q: 支払い方法は？
A: クレジットカード(VISA/Master/AMEX)、PayPay、銀行振込に対応しています。

Q: 領収書の発行は可能ですか？
A: 可能です。注文完了画面または注文履歴から発行できます。
"""

    def __init__(self):
        self.history: list[dict] = []

    def chat(self, user_message: str) -> str:
        self.history.append({"role": "user", "content": user_message})

        response = client.messages.create(
            model=MODEL,
            max_tokens=512,
            system=[
                {
                    "type": "text",
                    "text": (
                        "あなたは丁寧で親切なECサイトのカスタマーサポート担当です。"
                        "以下の社内FAQを参考に回答してください。"
                        "FAQにない質問は「担当者に確認します」と伝えてください。\n\n"
                        + self.FAQ_KNOWLEDGE
                    ),
                    "cache_control": {"type": "ephemeral"},  # FAQをキャッシュ
                }
            ],
            messages=self.history,
        )

        assistant_reply = response.content[0].text
        self.history.append({"role": "assistant", "content": assistant_reply})
        return assistant_reply


# ─────────────────────────────────────────────
# アイデア 4: 多言語 翻訳・ローカライゼーション サービス
# ─────────────────────────────────────────────
# ビジネスモデル: 越境EC・グローバル展開する中小企業向けに
#               高品質翻訳をDeepLより安価に提供するAPI型SaaS。
# 強み: 翻訳だけでなく「文化的なニュアンス調整」まで対応。
# ─────────────────────────────────────────────

def translate_with_context(
    text: str,
    target_language: str,
    context: str = "一般的なビジネス文書",
) -> dict:
    """
    文化的ニュアンスを考慮した翻訳を行う。

    Returns:
        {"translation": str, "notes": str}
        notes: 翻訳者メモ(文化差・言い回しの注意点など)
    """
    import json

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=(
            "あなたはプロの翻訳者です。"
            "翻訳結果と翻訳者メモをJSON形式で返してください。"
            "形式: {\"translation\": \"翻訳文\", \"notes\": \"注意点や文化的補足\"}"
        ),
        messages=[
            {
                "role": "user",
                "content": (
                    f"以下のテキストを{target_language}に翻訳してください。\n"
                    f"文脈: {context}\n\n"
                    f"テキスト:\n{text}"
                ),
            }
        ],
    )

    raw = response.content[0].text
    try:
        start = raw.find("{")
        end = raw.rfind("}") + 1
        return json.loads(raw[start:end])
    except (json.JSONDecodeError, ValueError):
        return {"translation": raw, "notes": ""}


# ─────────────────────────────────────────────
# アイデア 5: 個別最適化 学習支援ツール
# ─────────────────────────────────────────────
# ビジネスモデル: 個人向けサブスク (月額1,000〜3,000円) で
#               語学・資格・スキル習得をAIが個別サポート。
# 初期ターゲット: 英語学習、ITパスポート、簿記 などの資格勉強。
# ─────────────────────────────────────────────

def create_study_session(
    subject: str,
    user_level: str,
    weak_points: list[str],
) -> dict:
    """
    ユーザーの弱点に特化した学習セッション(問題+解説)を生成する。

    Returns:
        {"explanation": str, "quiz": list[dict], "next_steps": str}
    """
    import json

    weak_str = "、".join(weak_points) if weak_points else "なし"

    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        thinking={"type": "adaptive"},  # 問題設計に思考を活用
        system=(
            "あなたは優秀な家庭教師です。"
            "学習者のレベルと弱点を踏まえ、効果的な学習セッションを設計してください。"
            "JSON形式で返してください: "
            "{\"explanation\": \"今日のポイント解説\", "
            "\"quiz\": [{\"question\": \"問題\", \"answer\": \"答え\", \"hint\": \"ヒント\"}], "
            "\"next_steps\": \"次回の学習アドバイス\"}"
        ),
        messages=[
            {
                "role": "user",
                "content": (
                    f"科目: {subject}\n"
                    f"現在のレベル: {user_level}\n"
                    f"苦手な点: {weak_str}\n\n"
                    "上記に合わせた学習セッションを作成してください。"
                    "問題は3問、難易度は苦手点を重点的に扱ってください。"
                ),
            }
        ],
    )

    # thinking ブロックを除いてテキストブロックのみ取得
    text = next(b.text for b in response.content if b.type == "text")
    try:
        start = text.find("{")
        end = text.rfind("}") + 1
        return json.loads(text[start:end])
    except (json.JSONDecodeError, ValueError):
        return {"explanation": text, "quiz": [], "next_steps": ""}


# ─────────────────────────────────────────────
# デモ実行
# ─────────────────────────────────────────────

def demo():
    print("=" * 60)
    print("【アイデア1】SNSコンテンツ生成")
    print("=" * 60)
    content = generate_content(
        topic="新発売の抹茶フラペチーノ",
        platform="instagram",
        tone="親しみやすい",
    )
    print(content)

    print("\n" + "=" * 60)
    print("【アイデア2】文書レビュー")
    print("=" * 60)
    sample_doc = """
    本契約は甲（発注者）と乙（受注者）の間で締結される業務委託契約である。
    乙は甲の指定する業務を遂行し、甲は対価として月額50万円を支払う。
    本契約の有効期間は1年間とし、双方の合意なく解除する場合は
    3ヶ月前の書面通知を要する。
    """
    result = review_document(sample_doc)
    print(f"概要: {result.get('summary', '')[:100]}...")
    print(f"リスク: {result.get('risks', [])}")

    print("\n" + "=" * 60)
    print("【アイデア3】カスタマーサポートチャットボット")
    print("=" * 60)
    bot = SupportChatbot()
    reply = bot.chat("返品したいのですが、どうすればいいですか？")
    print(f"ボット: {reply}")

    print("\n" + "=" * 60)
    print("【アイデア4】翻訳・ローカライゼーション")
    print("=" * 60)
    translation = translate_with_context(
        text="お客様のご不満を真摯に受け止め、改善に努めてまいります。",
        target_language="英語",
        context="顧客対応メール",
    )
    print(f"翻訳: {translation.get('translation', '')}")
    print(f"メモ: {translation.get('notes', '')}")

    print("\n" + "=" * 60)
    print("【アイデア5】個別学習支援")
    print("=" * 60)
    session = create_study_session(
        subject="英語",
        user_level="TOEIC 500点レベル",
        weak_points=["現在完了形", "前置詞の使い分け"],
    )
    print(f"解説: {session.get('explanation', '')[:150]}...")
    if session.get("quiz"):
        q = session["quiz"][0]
        print(f"問題例: {q.get('question', '')}")
    print(f"次のステップ: {session.get('next_steps', '')}")


if __name__ == "__main__":
    demo()
