# AGENTS.md

このリポジトリは原神キャラ検索サイト（GitHub Pages・独自ドメイン: https://komaniya.com/ 。旧URL https://hagasara0122.github.io/Test/ は komaniya.com へ転送）。
ClaudeとChatGPTの両方で編集している。

詳しい仕様・決まりごと・未確認の点は **genshin-buff/CLAUDE.md** にまとめてあるので、作業前に必ず読むこと。
決まりごとを変えたときは、genshin-buff/CLAUDE.md も更新すること。

## 最低限のルール

- 作業は main の最新版から始める（もう一方のAIが先に変更している可能性がある）。
- 作業前に genshin-buff/LOG.md（作業ログ）の最近の記録も読む。ファイルがなければ作成する。
- genshin-buff/CLAUDE.md の仕様と矛盾する変更は、先にユーザーに確認する。
- 作業の最後（push の前）に、LOG.md の末尾へ「## 日付 / ChatGPT（またはClaude）」の見出しで変更したことと残った課題を追記する。仕様・決まりごとの変更やユーザーとの新しい合意があれば genshin-buff/CLAUDE.md も更新する。
- コミットメッセージは日本語で具体的に書く。
- サイト本体は genshin-buff/ 。main に push すると GitHub Actions（.github/workflows/static.yml）で自動公開される。
- フォント fonts/GenEiLateGoP.woff は使う文字だけのサブセット。新しい文字を追加したら genshin-buff で `bash tools/subset.sh` を実行して作り直す（元フォント tools/GenEiLateGoP_v2.ttf が必要）。元フォントがなければ再生成できないことをユーザーに伝える。
- プルダウンは標準の `<select>` の見た目にしない。サイト共通の黒いプルダウンを使う（詳しくは genshin-buff/CLAUDE.md の「プルダウン」）。スマホ幅で実際に開いて確認すること。
- tools/automark.py はファイル全体を実行するとデータファイルを上書きするので、そのまま実行しない。
- 返答は日本語で、スマホで読みやすく簡潔に。
