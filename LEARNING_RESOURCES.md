# AI実践知識を深めるための学習リソース

Claude APIをはじめとする生成AIを実務で活用するために役立つ書籍・記事をまとめました。
「理論」「プロンプトエンジニアリング」「エージェント開発」「実装・エンジニアリング」の4カテゴリに分けています。

---

## 1. AI・機械学習の基礎理論

実務で「なぜそう動くのか」を理解するための土台となる書籍です。

| 書籍 | 著者 | ポイント |
|------|------|---------|
| 『ゼロから作るDeep Learning』シリーズ | 斎藤康毅 | Pythonでニューラルネットワーク・Transformerを自作しながら学べる定番書 |
| 『深層学習』(第2版) | 岡谷貴之 | 日本語で読める理論書としての決定版。数式ベースでしっかり理解したい人向け |
| 『ITエンジニアのための生成AI開発 実践入門』 | 西見公宏ほか | LLMアプリケーション開発の実装パターンを日本語で解説 |
| *Speech and Language Processing* | Jurafsky & Martin (無料オンライン版あり) | NLP全般の教科書。Transformer以前/以後の流れを体系的に理解できる |
| *Deep Learning* | Goodfellow, Bengio, Courville (通称"The Deep Learning Book"、無料公開) | 理論の網羅性が高い古典。数学的基礎を固めたいとき |

---

## 2. プロンプトエンジニアリング・LLM活用

Claude APIを使ったサービス開発に直結する内容です。

- **Anthropic公式ドキュメント: Prompt Engineering Guide**
  https://docs.anthropic.com/claude/docs/prompt-engineering
  - Claudeに特化したプロンプト設計のベストプラクティス。本リポジトリの `business_ideas.py` で使っているキャッシュ制御やシステムプロンプト設計の元ネタもここにある

- **Anthropic Cookbook (GitHub)**
  https://github.com/anthropics/anthropic-cookbook
  - RAG、要約、分類、ツール利用など実装サンプルが豊富。コピペしてすぐ試せる

- **"Building Effective Agents" (Anthropic Engineering Blog)**
  https://www.anthropic.com/research/building-effective-agents
  - エージェント設計は複雑なフレームワークより単純なパターンの組み合わせが有効、という実務的知見。本リポジトリのようなAPI活用サービスを設計する際の指針になる

- **『プロンプトエンジニアリング実践入門』**
  技術評論社
  - ChatGPT/Claude/Geminiを横断したプロンプト設計技法を日本語で解説

---

## 3. AIエージェント・アプリケーション開発

「APIを叩くだけ」から一歩進んで、実用的なプロダクトを作るための知識です。

- **『LLMアプリケーション開発 実践入門』**
  オライリー・ジャパン
  - RAG、エージェント、評価(Evaluation)まで一通りカバー。日本語で読める実装重視の一冊

- **"Building A Generative AI Platform" (Chip Huyen)**
  https://huyenchip.com/2024/07/25/genai-platform.html
  - LLMプロダクトのアーキテクチャ全体像(ガードレール、キャッシュ、評価基盤など)を俯瞰できる良記事

- ***AI Engineering: Building Applications with Foundation Models*** (Chip Huyen, O'Reilly, 2025)
  - 「AIエンジニアリング」という職種の教科書的位置づけ。プロンプト設計からファインチューニング、評価まで実務目線で網羅

- **LangChain / LlamaIndex 公式ドキュメント**
  - RAGパイプラインやエージェントのオーケストレーション実装を学ぶ際の実践的リファレンス

---

## 4. AIビジネス・コスト設計

本リポジトリのテーマ(Claude APIを使ったビジネス化)に直結する内容です。

- **Anthropic: "Pricing" / "Prompt Caching" 公式ドキュメント**
  https://docs.anthropic.com/claude/docs/prompt-caching
  - 本リポジトリの `README.md` にあるコスト最適化(キャッシュで最大90%削減)の一次情報源

- **"State of AI Report"** (毎年公開)
  https://www.stateof.ai/
  - AI業界全体のトレンド・投資動向を年次で把握できる無料レポート

- **a16z: "16 Changes to the Way Enterprises Are Building and Buying Generative AI"**
  https://a16z.com/generative-ai-enterprise-2024/
  - 企業がどうLLMを採用しているかの実態調査。ビジネスアイデアの検証に役立つ

---

## おすすめの学び方

1. まず **Anthropic Cookbook** を手元で動かし、`business_ideas.py` と見比べながら実装パターンを掴む
2. **Prompt Engineering Guide** で設計原則を学び、既存プロンプトを改善してみる
3. 理論の穴を感じたら『ゼロから作るDeep Learning』や *Speech and Language Processing* で基礎を補強
4. サービス化を考えるなら "Building A Generative AI Platform" や a16z のレポートで全体設計・市場動向を把握
