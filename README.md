**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 딥러닝 설계도면 연구실 01 (DL BLUEPRINT)

조수 **하루**, 인턴 **모아**·**시아**가 대표 딥러닝 모델 9종을 한 장씩 "설계도면"으로 직접 그려 전달하고, **초파리 연구원**과 **주판봇**이 아홉 장을 한 장에 모아 감수하는 연구실 해설 시리즈입니다. 형식은 [LLM의 마법 주문서](https://adminmrobo.github.io/Automate_prompt_lab/)(터미널 머리 · 픽셀 글꼴 · 흰 배경)를 따릅니다.

- 사이트: https://adminmrobo.github.io/deep_learning_model_design_lab_01/
- 독자: AI를 처음 접하는 직장인·학생 (코드·수식을 몰라도 읽히게)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 도면 목록

| 번호 | 도면 | 계열 | 작성 |
|---|---|---|---|
| — | [INDEX](index.html) | 목차 · 도면 읽는 법 | — |
| DL-01 | [FNN · 피드포워드 신경망](01_fnn.html) | 기본 구조 | 조수 하루 |
| DL-02 | [CNN · 합성곱 신경망](02_cnn.html) | 기본 구조 | 조수 하루 |
| DL-03 | [RNN · 순환 신경망](03_rnn.html) | 순서·기억 | 인턴 모아 |
| DL-04 | [LSTM · 장단기 기억](04_lstm.html) | 순서·기억 | 인턴 모아 |
| DL-05 | [GRU · 게이트 순환 유닛](05_gru.html) | 순서·기억 | 인턴 모아 |
| DL-06 | [오토인코더](06_autoencoder.html) | 압축·생성 | 인턴 시아 |
| DL-07 | [DBN · 심층 신뢰 신경망](07_dbn.html) | 압축·생성 | 인턴 시아 |
| DL-08 | [GAN · 적대적 생성 신경망](08_gan.html) | 압축·생성 | 인턴 시아 |
| DL-09 | [트랜스포머](09_transformer.html) | 기본 구조 | 조수 하루 |
| DL-10 | [총괄 도면 감수](10_review.html) | 감수 | 초파리 연구원 · 주판봇 |
| 마지막 장 | [실전 연습장 · 설계 의뢰 접수처](practice/index.html) | 연습 | 판정 · 박사 |

도면 한 장의 순서: 3줄 요약 → 등장인물 → 전체 구조도(모눈 SVG) → 부품 명세 → 왜 이 설계 | 수식은 동료가 대신 질문(손계산) → 일상·현장 → 실험대 → AI 판단 코너 → 한계 → 확인 퀴즈 → 감수 메모 → 지식 색인·온톨로지 꾸러미.

## 감수 결과 요약

참고 자료(「9 Deep Learning Algorithms Every Engineer Should Know」 인포그래픽 10장, 작성자 표기 없음)에서 **고침 7건 · 보충 4건**을 반영했습니다. 그림은 모두 새로 그렸습니다. 자세한 내용은 [10 감수 의견서](10_review.html#errata).

## 폴더

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

다시 조립: `python3 build/build.py` (일부만: `python3 build/build.py 03 04`)

## 만든 사람

글 · 안상선 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (주)M-Robo 대표

캐릭터 설정·그림은 저작권자 허락 없이 사용할 수 없습니다.

---

<a id="en"></a>

# Deep Learning Blueprint Lab 01 (DL BLUEPRINT)

A lab commentary series in which assistant **Haru**, interns **Moa** and **Sia** each draw nine representative deep learning models as "blueprints", one sheet each, and the **Fruit Fly Researcher** and **AbaBot** review the nine sheets together on one page. The format follows the [LLM Magic Spellbook](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal header · pixel font · white background).

- Site: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html
- Readers: office workers and students new to AI (readable without code or math)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto switch: on first visiting a Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address keeps you there.
- Append `?lang=en` (or the matching code) to the address to open that language directly.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Drawing list

| No. | Sheet | Series | Drawn by |
|---|---|---|---|
| — | [INDEX](index.en.html) | Contents · how to read a sheet | — |
| DL-01 | [FNN · Feedforward neural network](01_fnn.en.html) | Basic structure | Assistant Haru |
| DL-02 | [CNN · Convolutional neural network](02_cnn.en.html) | Basic structure | Assistant Haru |
| DL-03 | [RNN · Recurrent neural network](03_rnn.en.html) | Sequence & memory | Intern Moa |
| DL-04 | [LSTM · Long short-term memory](04_lstm.en.html) | Sequence & memory | Intern Moa |
| DL-05 | [GRU · Gated recurrent unit](05_gru.en.html) | Sequence & memory | Intern Moa |
| DL-06 | [Autoencoder](06_autoencoder.en.html) | Compression & generation | Intern Sia |
| DL-07 | [DBN · Deep belief network](07_dbn.en.html) | Compression & generation | Intern Sia |
| DL-08 | [GAN · Generative adversarial network](08_gan.en.html) | Compression & generation | Intern Sia |
| DL-09 | [Transformer](09_transformer.en.html) | Basic structure | Assistant Haru |
| DL-10 | [Overall blueprint review](10_review.en.html) | Reviewed by | Fruit Fly Researcher · AbaBot |
| Last sheet | [Practice bench · Design request desk](practice/index.en.html) | Practice | Verdict · Doctor |

Order within one sheet: three-line summary → characters → overall structure (grid SVG) → parts list → why this design | a colleague asks the formulas (hand calculation) → everyday & field use → test bench → AI judgment corner → limits → check quiz → review notes → index & ontology bundle.

## Review summary

We applied **7 corrections and 4 additions** from the reference materials (the "9 Deep Learning Algorithms Every Engineer Should Know" infographic, 10 sheets, author not stated). All drawings were newly drawn. Details in [10 Review notes](10_review.en.html#errata).

## Folder

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Rebuild: `python3 build/build.py` (only some: `python3 build/build.py 03 04`)

## Made by

Text · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

Character settings and illustrations may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 深度学习设计图纸实验室 01 (DL BLUEPRINT)

助手 **Haru**、实习生 **Moa**·**Sia** 将九种代表性深度学习模型各绘制成一张"设计图纸"并交付，**果蝇研究员**与**算盘宝**将九张图纸汇总审校的实验室讲解系列。版式遵循 [LLM 魔法咒语书](https://adminmrobo.github.io/Automate_prompt_lab/)（终端标题栏 · 像素字体 · 白色背景）。

- 网站：https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html
- 读者：初次接触 AI 的上班族与学生（不懂代码与公式也能读懂）

## 语言

本系列提供韩语原版及六种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版本。若直接打开翻译版网址，则原样打开。
- 在网址末尾加上如 `?lang=en` 即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 图纸目录

| 编号 | 图纸 | 系列 | 绘制 |
|---|---|---|---|
| — | [INDEX](index.zh.html) | 目录 · 图纸阅读方法 | — |
| DL-01 | [FNN · 前馈神经网络](01_fnn.zh.html) | 基本结构 | 助手 Haru |
| DL-02 | [CNN · 卷积神经网络](02_cnn.zh.html) | 基本结构 | 助手 Haru |
| DL-03 | [RNN · 循环神经网络](03_rnn.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-04 | [LSTM · 长短期记忆](04_lstm.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-05 | [GRU · 门控循环单元](05_gru.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-06 | [自编码器](06_autoencoder.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-07 | [DBN · 深度信念网络](07_dbn.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-08 | [GAN · 生成对抗网络](08_gan.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-09 | [Transformer](09_transformer.zh.html) | 基本结构 | 助手 Haru |
| DL-10 | [总览图纸审校](10_review.zh.html) | 审校 | 果蝇研究员 · 算盘宝 |
| 最后一张 | [实战练习室 · 设计委托受理处](practice/index.zh.html) | 练习 | 判定 · 博士 |

一张图纸的顺序：三行摘要 → 登场人物 → 整体结构图（方格 SVG）→ 零件清单 → 为什么这样设计 | 公式交给同事提问（手算）→ 日常·现场 → 实验台 → AI 判断角 → 局限 → 确认测验 → 审校笔记 → 知识索引·本体论包。

## 审校结果摘要

已反映参考资料（「9 Deep Learning Algorithms Every Engineer Should Know」信息图 10 张，未标注作者）中的**修改 7 处 · 补充 4 处**。图画均为重新绘制。详情见 [10 审校意见书](10_review.zh.html#errata)。

## 文件夹

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

重新构建：`python3 build/build.py`（仅部分：`python3 build/build.py 03 04`）

## 制作者

撰文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

角色设定与插图未经版权所有者许可不得使用。

---

<a id="ja"></a>

# ディープラーニング設計図面研究室 01 (DL BLUEPRINT)

助手 **ハル**、インターン **モア**・**シア** が代表的なディープラーニングモデル9種を一枚ずつ「設計図面」として直接描いて届け、**ショウジョウバエ研究員** と **アバボット** が十枚を一枚にまとめて監修する研究室の解説シリーズです。形式は [LLMの魔法の呪文書](https://adminmrobo.github.io/Automate_prompt_lab/)（ターミナルの頭・ピクセルフォント・白背景）に従います。

- サイト: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html
- 読者: AIを初めて知る会社員・学生（コードや数式を知らなくても読めるように）

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 開く |
|---|---|---|
| 한국어 | `index.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 図面目録

| 番号 | 図面 | 系列 | 作成 |
|---|---|---|---|
| — | [INDEX](index.ja.html) | 目次 · 図面の読み方 | — |
| DL-01 | [FNN · フィードフォワード・ニューラルネットワーク](01_fnn.ja.html) | 基本構造 | 助手ハル |
| DL-02 | [CNN · 畳み込みニューラルネットワーク](02_cnn.ja.html) | 基本構造 | 助手ハル |
| DL-03 | [RNN · 再帰型ニューラルネットワーク](03_rnn.ja.html) | 順序・記憶 | インターンのモア |
| DL-04 | [LSTM · 長短期記憶](04_lstm.ja.html) | 順序・記憶 | インターンのモア |
| DL-05 | [GRU · ゲート付き再帰ユニット](05_gru.ja.html) | 順序・記憶 | インターンのモア |
| DL-06 | [オートエンコーダ](06_autoencoder.ja.html) | 圧縮・生成 | インターンのシア |
| DL-07 | [DBN · 深層信念ネットワーク](07_dbn.ja.html) | 圧縮・生成 | インターンのシア |
| DL-08 | [GAN · 敵対的生成ネットワーク](08_gan.ja.html) | 圧縮・生成 | インターンのシア |
| DL-09 | [トランスフォーマー](09_transformer.ja.html) | 基本構造 | 助手ハル |
| DL-10 | [総括図面の監修](10_review.ja.html) | 監修 | ショウジョウバエ研究員・アバボット |
| 最後の一枚 | [実践演習室 · 設計依頼受付](practice/index.ja.html) | 演習 | 判定 · 博士 |

図面一枚の順序: 3行要約 → 登場人物 → 全体構造図（方眼SVG） → 部品明細 → なぜこの設計 | 数式は仲間が代わりに質問（手計算） → 日常・現場 → 実験台 → AI判断コーナー → 限界 → 確認クイズ → 監修メモ → 索引・オントロジーの束。

## 監修結果の要約

参考資料（「9 Deep Learning Algorithms Every Engineer Should Know」インフォグラフィック10枚、作成者表記なし）から、**直し7件・補足4件**を反映しました。図はすべて新たに描いています。詳しくは [10 監修意見書](10_review.ja.html#errata)。

## フォルダ

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

組み直し: `python3 build/build.py`（一部だけ: `python3 build/build.py 03 04`）

## 作った人

文 · アン・サンソン (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

キャラクター設定・絵は著作権者の許可なく使用できません。

---

<a id="uz"></a>

# Chuqur o‘rganish chizmalari laboratoriyasi 01 (DL BLUEPRINT)

Yordamchi **Haru**, stajyorlar **Moa**·**Sia** asosiy chuqur o‘rganish modellarining 9 turini bir-bir «chizma» qilib topshiradi, **Drosophila tadqiqotchisi** va **AbaBot** esa to‘qqiz varaqni bitta varaqqa jamlab nazorat qiladi. [LLM sehrli buyruqnomasi](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal bosh qismi · piksel shrift · oq fon) uslubiga amal qilinadi.

- Sayt: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html
- Auditoriya: AI ga yangi kirgan xodimlar va talabalar (kod va formulalarni bilmasdan o‘qishi uchun)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxa bilan o‘qiladi.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Chizmalar ro'yxati

| Raqam | Chizma | Oila | Tuzuvchi |
|---|---|---|---|
| — | [INDEX](index.uz.html) | Mundarija · chizmani o‘qish usuli | — |
| DL-01 | [FNN · Feedforward neyron tarmoq](01_fnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-02 | [CNN · Konvolyutsion neyron tarmoq](02_cnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-03 | [RNN · Rekurrent neyron tarmoq](03_rnn.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-04 | [LSTM · Uzoq-qisqa muddatli xotira](04_lstm.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-05 | [GRU · Gate recurrent unit](05_gru.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-06 | [Avtoenkoder](06_autoencoder.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-07 | [DBN · Chuqur ishonch tarmog‘i](07_dbn.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-08 | [GAN · Raqobatlashuvchi generativ tarmoq](08_gan.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-09 | [Transformer](09_transformer.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-10 | [Umumiy chizma nazorati](10_review.uz.html) | Tekshiruv | Meva pashshasi tadqiqotchisi · AbaBot |
| Oxirgi varaq | [Amaliyot xonasi · Loyiha buyurtma qabulxonasi](practice/index.uz.html) | Mashq | Hukm · Doktor |

Bir chizma tartibi: 3 qatorli xulosa → qatnashuvchilar → umumiy tuzilma (katakli SVG) → qismlar ro‘yxati → nega aynan shunday | formulalarni hamkasb so‘raydi (qo‘lda hisob) → kundalik·dala → tajriba stoli → AI hukm burchagi → cheklovlar → tekshiruv testi → nazorat eslatmalari → atamalar indeksi·ontologiya to‘plami.

## Nazorat natijasi xulosasi

Manba ("9 Deep Learning Algorithms Every Engineer Should Know" infografikasi, 10 varaq, muallif ko‘rsatilmagan) bo‘yicha **7 ta tuzatish · 4 ta qo‘shimcha** kiritildi. Rasmlar hammasi qayta chizildi. Batafsil: [10 nazorat xulosasi](10_review.uz.html#errata).

## Papka

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Qayta yig‘ish: `python3 build/build.py` (faqat ba’zilari: `python3 build/build.py 03 04`)

## Muallif

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Qahramon sozlamalari va rasmlar mualliflik huquqi egasining ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория чертежей глубокого обучения 01 (DL BLUEPRINT)

Серия лабораторных разборов, где ассистент **Хару**, стажёрки **Моа** и **Сия** по одному рисуют «чертежи» девяти основных моделей глубокого обучения, а **Дрозофила** и **АбаБот** проверяют все листы вместе. Оформление следует [Магическим заклинаниям LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (шапка терминала · пиксельный шрифт · белый фон).

- Сайт: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html
- Читатели: начинающие офисные работники и студенты (читается без кода и формул)

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 справа внизу. Выбор запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на перевод этого языка. Если вы зашли по адресу перевода, он открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` и т.п.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Список чертежей

| Номер | Чертёж | Серия | Автор |
|---|---|---|---|
| — | [INDEX](index.ru.html) | Оглавление · как читать чертёж | — |
| DL-01 | [FNN · Полносвязная нейросеть](01_fnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-02 | [CNN · Сверточная нейросеть](02_cnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-03 | [RNN · Рекуррентная нейросеть](03_rnn.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-04 | [LSTM · Долгая краткосрочная память](04_lstm.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-05 | [GRU · Управляемый рекуррентный блок](05_gru.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-06 | [Автоэнкодер](06_autoencoder.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-07 | [DBN · Глубокая сеть доверия](07_dbn.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-08 | [GAN · Порождающая состязательная сеть](08_gan.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-09 | [Трансформер](09_transformer.ru.html) | Базовые структуры | Ассистент Хару |
| DL-10 | [Проверка сводного чертежа](10_review.ru.html) | Проверка | Дрозофила · АбаБот |
| Последний лист | [Практикум · Приёмная заявок на проектирование](practice/index.ru.html) | Практика | Оценка · доктор |

Порядок листа: 3 строки → действующие лица → общая схема (сетка SVG) → спецификация деталей → почему такая конструкция | Формулы — коллега задаёт вопросы (ручной расчёт) → повседневность и производство → испытательный стенд → угол суждений ИИ → ограничения → викторина → заметки проверки → указатель знаний и онтология.

## Итоги проверки

По справочному материалу («9 Deep Learning Algorithms Every Engineer Should Know», 10 слайдов, автор не указан) учтены **7 исправлений и 4 дополнения**. Все рисунки нарисованы заново. Подробнее: [10 отчёт проверки](10_review.ru.html#errata).

## Папка

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Пересборка: `python3 build/build.py` (только часть: `python3 build/build.py 03 04`)

## Авторы

Текст · Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Персонажи и иллюстрации нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Phòng nghiên cứu bản vẽ học sâu 01 (DL BLUEPRINT)

Loạt bài giải thích phòng nghiên cứu, trong đó trợ lý **Haru**, thực tập sinh **Moa** và **Sia** tự vẽ chín mô hình học sâu tiêu biểu thành "bản vẽ thiết kế" từng tờ, và **Nhà nghiên cứu Ruồi giấm** cùng **AbaBot** thẩm định chín tờ đó gộp thành một tờ. Định dạng theo [Bùa chú prompt LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (đầu terminal · phông pixel · nền trắng).

- Trang: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html
- Đối tượng: nhân viên văn phòng và sinh viên mới tiếp cận AI (đọc được mà không cần biết code hay công thức)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc ở banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Danh mục bản vẽ

| Số | Bản vẽ | Họ | Soạn |
|---|---|---|---|
| — | [INDEX](index.vi.html) | Mục lục · Cách đọc bản vẽ | — |
| DL-01 | [FNN · Mạng nơ-ron truyền thẳng](01_fnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-02 | [CNN · Mạng nơ-ron tích chập](02_cnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-03 | [RNN · Mạng nơ-ron hồi quy](03_rnn.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-04 | [LSTM · Ghi nhớ dài-ngắn](04_lstm.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-05 | [GRU · Đơn vị hồi quy có cổng](05_gru.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-06 | [Autoencoder](06_autoencoder.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-07 | [DBN · Mạng niềm tin sâu](07_dbn.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-08 | [GAN · Mạng đối nghịch sinh](08_gan.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-09 | [Transformer](09_transformer.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-10 | [Thẩm định bản vẽ tổng hợp](10_review.vi.html) | Thẩm định | Nhà nghiên cứu Ruồi giấm · AbaBot |
| Trang cuối | [Phòng luyện tập · Tiếp nhận yêu cầu thiết kế](practice/index.vi.html) | Luyện tập | Phán quyết · Tiến sĩ |

Thứ tự một bản vẽ: tóm tắt 3 dòng → nhân vật → sơ đồ tổng thể (SVG lưới) → bảng linh kiện → vì sao thiết kế này | công thức do đồng nghiệp hỏi (tính tay) → đời sống·hiện trường → bàn thí nghiệm → góc phán đoán AI → hạn chế → câu đố kiểm tra → ghi chú thẩm định → chỉ mục tri thức·gói ontology.

## Tóm tắt thẩm định

Đã phản ánh **7 chỗ sửa · 4 chỗ bổ sung** từ tài liệu tham khảo (infographic 10 trang "9 Deep Learning Algorithms Every Engineer Should Know", không ghi tác giả). Tất cả hình đều vẽ mới. Chi tiết xem [10 Ý kiến thẩm định](10_review.vi.html#errata).

## Thư mục

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Dựng lại: `python3 build/build.py` (chỉ một phần: `python3 build/build.py 03 04`)

## Người làm

Tác giả · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc M-Robo

Thiết lập nhân vật và hình vẽ không được sử dụng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Deep Learning Blueprint Lab 01 (DL BLUEPRINT)

A lab commentary series in which assistant **Haru**, interns **Moa** and **Sia** each draw nine representative deep learning models as "blueprints", one sheet each, and the **Fruit Fly Researcher** and **AbaBot** review the nine sheets together on one page. The format follows the [LLM Magic Spellbook](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal header · pixel font · white background).

- Site: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html
- Readers: office workers and students new to AI (readable without code or math)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto switch: on first visiting a Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address keeps you there.
- Append `?lang=en` (or the matching code) to the address to open that language directly.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Drawing list

| No. | Sheet | Series | Drawn by |
|---|---|---|---|
| — | [INDEX](index.en.html) | Contents · how to read a sheet | — |
| DL-01 | [FNN · Feedforward neural network](01_fnn.en.html) | Basic structure | Assistant Haru |
| DL-02 | [CNN · Convolutional neural network](02_cnn.en.html) | Basic structure | Assistant Haru |
| DL-03 | [RNN · Recurrent neural network](03_rnn.en.html) | Sequence & memory | Intern Moa |
| DL-04 | [LSTM · Long short-term memory](04_lstm.en.html) | Sequence & memory | Intern Moa |
| DL-05 | [GRU · Gated recurrent unit](05_gru.en.html) | Sequence & memory | Intern Moa |
| DL-06 | [Autoencoder](06_autoencoder.en.html) | Compression & generation | Intern Sia |
| DL-07 | [DBN · Deep belief network](07_dbn.en.html) | Compression & generation | Intern Sia |
| DL-08 | [GAN · Generative adversarial network](08_gan.en.html) | Compression & generation | Intern Sia |
| DL-09 | [Transformer](09_transformer.en.html) | Basic structure | Assistant Haru |
| DL-10 | [Overall blueprint review](10_review.en.html) | Reviewed by | Fruit Fly Researcher · AbaBot |
| Last sheet | [Practice bench · Design request desk](practice/index.en.html) | Practice | Verdict · Doctor |

Order within one sheet: three-line summary → characters → overall structure (grid SVG) → parts list → why this design | a colleague asks the formulas (hand calculation) → everyday & field use → test bench → AI judgment corner → limits → check quiz → review notes → index & ontology bundle.

## Review summary

We applied **7 corrections and 4 additions** from the reference materials (the "9 Deep Learning Algorithms Every Engineer Should Know" infographic, 10 sheets, author not stated). All drawings were newly drawn. Details in [10 Review notes](10_review.en.html#errata).

## Folder

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Rebuild: `python3 build/build.py` (only some: `python3 build/build.py 03 04`)

## Made by

Text · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

Character settings and illustrations may not be used without permission from the copyright holder.

---

<a id="en"></a>

# Deep Learning Blueprint Lab 01 (DL BLUEPRINT)

A lab commentary series in which assistant **Haru**, interns **Moa** and **Sia** each draw nine representative deep learning models as "blueprints", one sheet each, and the **Fruit Fly Researcher** and **AbaBot** review the nine sheets together on one page. The format follows the [LLM Magic Spellbook](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal header · pixel font · white background).

- Site: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html
- Readers: office workers and students new to AI (readable without code or math)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto switch: on first visiting a Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address keeps you there.
- Append `?lang=en` (or the matching code) to the address to open that language directly.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Drawing list

| No. | Sheet | Series | Drawn by |
|---|---|---|---|
| — | [INDEX](index.en.html) | Contents · how to read a sheet | — |
| DL-01 | [FNN · Feedforward neural network](01_fnn.en.html) | Basic structure | Assistant Haru |
| DL-02 | [CNN · Convolutional neural network](02_cnn.en.html) | Basic structure | Assistant Haru |
| DL-03 | [RNN · Recurrent neural network](03_rnn.en.html) | Sequence & memory | Intern Moa |
| DL-04 | [LSTM · Long short-term memory](04_lstm.en.html) | Sequence & memory | Intern Moa |
| DL-05 | [GRU · Gated recurrent unit](05_gru.en.html) | Sequence & memory | Intern Moa |
| DL-06 | [Autoencoder](06_autoencoder.en.html) | Compression & generation | Intern Sia |
| DL-07 | [DBN · Deep belief network](07_dbn.en.html) | Compression & generation | Intern Sia |
| DL-08 | [GAN · Generative adversarial network](08_gan.en.html) | Compression & generation | Intern Sia |
| DL-09 | [Transformer](09_transformer.en.html) | Basic structure | Assistant Haru |
| DL-10 | [Overall blueprint review](10_review.en.html) | Reviewed by | Fruit Fly Researcher · AbaBot |
| Last sheet | [Practice bench · Design request desk](practice/index.en.html) | Practice | Verdict · Doctor |

Order within one sheet: three-line summary → characters → overall structure (grid SVG) → parts list → why this design | a colleague asks the formulas (hand calculation) → everyday & field use → test bench → AI judgment corner → limits → check quiz → review notes → index & ontology bundle.

## Review summary

We applied **7 corrections and 4 additions** from the reference materials (the "9 Deep Learning Algorithms Every Engineer Should Know" infographic, 10 sheets, author not stated). All drawings were newly drawn. Details in [10 Review notes](10_review.en.html#errata).

## Folder

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Rebuild: `python3 build/build.py` (only some: `python3 build/build.py 03 04`)

## Made by

Text · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

Character settings and illustrations may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 深度学习设计图纸实验室 01 (DL BLUEPRINT)

助手 **Haru**、实习生 **Moa**·**Sia** 将九种代表性深度学习模型各绘制成一张"设计图纸"并交付，**果蝇研究员**与**算盘宝**将九张图纸汇总审校的实验室讲解系列。版式遵循 [LLM 魔法咒语书](https://adminmrobo.github.io/Automate_prompt_lab/)（终端标题栏 · 像素字体 · 白色背景）。

- 网站：https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html
- 读者：初次接触 AI 的上班族与学生（不懂代码与公式也能读懂）

## 语言

本系列提供韩语原版及六种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版本。若直接打开翻译版网址，则原样打开。
- 在网址末尾加上如 `?lang=en` 即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 图纸目录

| 编号 | 图纸 | 系列 | 绘制 |
|---|---|---|---|
| — | [INDEX](index.zh.html) | 目录 · 图纸阅读方法 | — |
| DL-01 | [FNN · 前馈神经网络](01_fnn.zh.html) | 基本结构 | 助手 Haru |
| DL-02 | [CNN · 卷积神经网络](02_cnn.zh.html) | 基本结构 | 助手 Haru |
| DL-03 | [RNN · 循环神经网络](03_rnn.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-04 | [LSTM · 长短期记忆](04_lstm.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-05 | [GRU · 门控循环单元](05_gru.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-06 | [自编码器](06_autoencoder.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-07 | [DBN · 深度信念网络](07_dbn.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-08 | [GAN · 生成对抗网络](08_gan.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-09 | [Transformer](09_transformer.zh.html) | 基本结构 | 助手 Haru |
| DL-10 | [总览图纸审校](10_review.zh.html) | 审校 | 果蝇研究员 · 算盘宝 |
| 最后一张 | [实战练习室 · 设计委托受理处](practice/index.zh.html) | 练习 | 判定 · 博士 |

一张图纸的顺序：三行摘要 → 登场人物 → 整体结构图（方格 SVG）→ 零件清单 → 为什么这样设计 | 公式交给同事提问（手算）→ 日常·现场 → 实验台 → AI 判断角 → 局限 → 确认测验 → 审校笔记 → 知识索引·本体论包。

## 审校结果摘要

已反映参考资料（「9 Deep Learning Algorithms Every Engineer Should Know」信息图 10 张，未标注作者）中的**修改 7 处 · 补充 4 处**。图画均为重新绘制。详情见 [10 审校意见书](10_review.zh.html#errata)。

## 文件夹

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

重新构建：`python3 build/build.py`（仅部分：`python3 build/build.py 03 04`）

## 制作者

撰文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

角色设定与插图未经版权所有者许可不得使用。

---

<a id="ja"></a>

# ディープラーニング設計図面研究室 01 (DL BLUEPRINT)

助手 **ハル**、インターン **モア**・**シア** が代表的なディープラーニングモデル9種を一枚ずつ「設計図面」として直接描いて届け、**ショウジョウバエ研究員** と **アバボット** が十枚を一枚にまとめて監修する研究室の解説シリーズです。形式は [LLMの魔法の呪文書](https://adminmrobo.github.io/Automate_prompt_lab/)（ターミナルの頭・ピクセルフォント・白背景）に従います。

- サイト: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html
- 読者: AIを初めて知る会社員・学生（コードや数式を知らなくても読めるように）

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 開く |
|---|---|---|
| 한국어 | `index.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 図面目録

| 番号 | 図面 | 系列 | 作成 |
|---|---|---|---|
| — | [INDEX](index.ja.html) | 目次 · 図面の読み方 | — |
| DL-01 | [FNN · フィードフォワード・ニューラルネットワーク](01_fnn.ja.html) | 基本構造 | 助手ハル |
| DL-02 | [CNN · 畳み込みニューラルネットワーク](02_cnn.ja.html) | 基本構造 | 助手ハル |
| DL-03 | [RNN · 再帰型ニューラルネットワーク](03_rnn.ja.html) | 順序・記憶 | インターンのモア |
| DL-04 | [LSTM · 長短期記憶](04_lstm.ja.html) | 順序・記憶 | インターンのモア |
| DL-05 | [GRU · ゲート付き再帰ユニット](05_gru.ja.html) | 順序・記憶 | インターンのモア |
| DL-06 | [オートエンコーダ](06_autoencoder.ja.html) | 圧縮・生成 | インターンのシア |
| DL-07 | [DBN · 深層信念ネットワーク](07_dbn.ja.html) | 圧縮・生成 | インターンのシア |
| DL-08 | [GAN · 敵対的生成ネットワーク](08_gan.ja.html) | 圧縮・生成 | インターンのシア |
| DL-09 | [トランスフォーマー](09_transformer.ja.html) | 基本構造 | 助手ハル |
| DL-10 | [総括図面の監修](10_review.ja.html) | 監修 | ショウジョウバエ研究員・アバボット |
| 最後の一枚 | [実践演習室 · 設計依頼受付](practice/index.ja.html) | 演習 | 判定 · 博士 |

図面一枚の順序: 3行要約 → 登場人物 → 全体構造図（方眼SVG） → 部品明細 → なぜこの設計 | 数式は仲間が代わりに質問（手計算） → 日常・現場 → 実験台 → AI判断コーナー → 限界 → 確認クイズ → 監修メモ → 索引・オントロジーの束。

## 監修結果の要約

参考資料（「9 Deep Learning Algorithms Every Engineer Should Know」インフォグラフィック10枚、作成者表記なし）から、**直し7件・補足4件**を反映しました。図はすべて新たに描いています。詳しくは [10 監修意見書](10_review.ja.html#errata)。

## フォルダ

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

組み直し: `python3 build/build.py`（一部だけ: `python3 build/build.py 03 04`）

## 作った人

文 · アン・サンソン (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

キャラクター設定・絵は著作権者の許可なく使用できません。

---

<a id="uz"></a>

# Chuqur o‘rganish chizmalari laboratoriyasi 01 (DL BLUEPRINT)

Yordamchi **Haru**, stajyorlar **Moa**·**Sia** asosiy chuqur o‘rganish modellarining 9 turini bir-bir «chizma» qilib topshiradi, **Drosophila tadqiqotchisi** va **AbaBot** esa to‘qqiz varaqni bitta varaqqa jamlab nazorat qiladi. [LLM sehrli buyruqnomasi](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal bosh qismi · piksel shrift · oq fon) uslubiga amal qilinadi.

- Sayt: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html
- Auditoriya: AI ga yangi kirgan xodimlar va talabalar (kod va formulalarni bilmasdan o‘qishi uchun)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxa bilan o‘qiladi.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Chizmalar ro'yxati

| Raqam | Chizma | Oila | Tuzuvchi |
|---|---|---|---|
| — | [INDEX](index.uz.html) | Mundarija · chizmani o‘qish usuli | — |
| DL-01 | [FNN · Feedforward neyron tarmoq](01_fnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-02 | [CNN · Konvolyutsion neyron tarmoq](02_cnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-03 | [RNN · Rekurrent neyron tarmoq](03_rnn.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-04 | [LSTM · Uzoq-qisqa muddatli xotira](04_lstm.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-05 | [GRU · Gate recurrent unit](05_gru.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-06 | [Avtoenkoder](06_autoencoder.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-07 | [DBN · Chuqur ishonch tarmog‘i](07_dbn.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-08 | [GAN · Raqobatlashuvchi generativ tarmoq](08_gan.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-09 | [Transformer](09_transformer.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-10 | [Umumiy chizma nazorati](10_review.uz.html) | Tekshiruv | Meva pashshasi tadqiqotchisi · AbaBot |
| Oxirgi varaq | [Amaliyot xonasi · Loyiha buyurtma qabulxonasi](practice/index.uz.html) | Mashq | Hukm · Doktor |

Bir chizma tartibi: 3 qatorli xulosa → qatnashuvchilar → umumiy tuzilma (katakli SVG) → qismlar ro‘yxati → nega aynan shunday | formulalarni hamkasb so‘raydi (qo‘lda hisob) → kundalik·dala → tajriba stoli → AI hukm burchagi → cheklovlar → tekshiruv testi → nazorat eslatmalari → atamalar indeksi·ontologiya to‘plami.

## Nazorat natijasi xulosasi

Manba ("9 Deep Learning Algorithms Every Engineer Should Know" infografikasi, 10 varaq, muallif ko‘rsatilmagan) bo‘yicha **7 ta tuzatish · 4 ta qo‘shimcha** kiritildi. Rasmlar hammasi qayta chizildi. Batafsil: [10 nazorat xulosasi](10_review.uz.html#errata).

## Papka

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Qayta yig‘ish: `python3 build/build.py` (faqat ba’zilari: `python3 build/build.py 03 04`)

## Muallif

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Qahramon sozlamalari va rasmlar mualliflik huquqi egasining ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория чертежей глубокого обучения 01 (DL BLUEPRINT)

Серия лабораторных разборов, где ассистент **Хару**, стажёрки **Моа** и **Сия** по одному рисуют «чертежи» девяти основных моделей глубокого обучения, а **Дрозофила** и **АбаБот** проверяют все листы вместе. Оформление следует [Магическим заклинаниям LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (шапка терминала · пиксельный шрифт · белый фон).

- Сайт: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html
- Читатели: начинающие офисные работники и студенты (читается без кода и формул)

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 справа внизу. Выбор запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на перевод этого языка. Если вы зашли по адресу перевода, он открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` и т.п.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Список чертежей

| Номер | Чертёж | Серия | Автор |
|---|---|---|---|
| — | [INDEX](index.ru.html) | Оглавление · как читать чертёж | — |
| DL-01 | [FNN · Полносвязная нейросеть](01_fnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-02 | [CNN · Сверточная нейросеть](02_cnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-03 | [RNN · Рекуррентная нейросеть](03_rnn.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-04 | [LSTM · Долгая краткосрочная память](04_lstm.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-05 | [GRU · Управляемый рекуррентный блок](05_gru.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-06 | [Автоэнкодер](06_autoencoder.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-07 | [DBN · Глубокая сеть доверия](07_dbn.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-08 | [GAN · Порождающая состязательная сеть](08_gan.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-09 | [Трансформер](09_transformer.ru.html) | Базовые структуры | Ассистент Хару |
| DL-10 | [Проверка сводного чертежа](10_review.ru.html) | Проверка | Дрозофила · АбаБот |
| Последний лист | [Практикум · Приёмная заявок на проектирование](practice/index.ru.html) | Практика | Оценка · доктор |

Порядок листа: 3 строки → действующие лица → общая схема (сетка SVG) → спецификация деталей → почему такая конструкция | Формулы — коллега задаёт вопросы (ручной расчёт) → повседневность и производство → испытательный стенд → угол суждений ИИ → ограничения → викторина → заметки проверки → указатель знаний и онтология.

## Итоги проверки

По справочному материалу («9 Deep Learning Algorithms Every Engineer Should Know», 10 слайдов, автор не указан) учтены **7 исправлений и 4 дополнения**. Все рисунки нарисованы заново. Подробнее: [10 отчёт проверки](10_review.ru.html#errata).

## Папка

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Пересборка: `python3 build/build.py` (только часть: `python3 build/build.py 03 04`)

## Авторы

Текст · Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Персонажи и иллюстрации нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Phòng nghiên cứu bản vẽ học sâu 01 (DL BLUEPRINT)

Loạt bài giải thích phòng nghiên cứu, trong đó trợ lý **Haru**, thực tập sinh **Moa** và **Sia** tự vẽ chín mô hình học sâu tiêu biểu thành "bản vẽ thiết kế" từng tờ, và **Nhà nghiên cứu Ruồi giấm** cùng **AbaBot** thẩm định chín tờ đó gộp thành một tờ. Định dạng theo [Bùa chú prompt LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (đầu terminal · phông pixel · nền trắng).

- Trang: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html
- Đối tượng: nhân viên văn phòng và sinh viên mới tiếp cận AI (đọc được mà không cần biết code hay công thức)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc ở banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Danh mục bản vẽ

| Số | Bản vẽ | Họ | Soạn |
|---|---|---|---|
| — | [INDEX](index.vi.html) | Mục lục · Cách đọc bản vẽ | — |
| DL-01 | [FNN · Mạng nơ-ron truyền thẳng](01_fnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-02 | [CNN · Mạng nơ-ron tích chập](02_cnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-03 | [RNN · Mạng nơ-ron hồi quy](03_rnn.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-04 | [LSTM · Ghi nhớ dài-ngắn](04_lstm.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-05 | [GRU · Đơn vị hồi quy có cổng](05_gru.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-06 | [Autoencoder](06_autoencoder.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-07 | [DBN · Mạng niềm tin sâu](07_dbn.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-08 | [GAN · Mạng đối nghịch sinh](08_gan.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-09 | [Transformer](09_transformer.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-10 | [Thẩm định bản vẽ tổng hợp](10_review.vi.html) | Thẩm định | Nhà nghiên cứu Ruồi giấm · AbaBot |
| Trang cuối | [Phòng luyện tập · Tiếp nhận yêu cầu thiết kế](practice/index.vi.html) | Luyện tập | Phán quyết · Tiến sĩ |

Thứ tự một bản vẽ: tóm tắt 3 dòng → nhân vật → sơ đồ tổng thể (SVG lưới) → bảng linh kiện → vì sao thiết kế này | công thức do đồng nghiệp hỏi (tính tay) → đời sống·hiện trường → bàn thí nghiệm → góc phán đoán AI → hạn chế → câu đố kiểm tra → ghi chú thẩm định → chỉ mục tri thức·gói ontology.

## Tóm tắt thẩm định

Đã phản ánh **7 chỗ sửa · 4 chỗ bổ sung** từ tài liệu tham khảo (infographic 10 trang "9 Deep Learning Algorithms Every Engineer Should Know", không ghi tác giả). Tất cả hình đều vẽ mới. Chi tiết xem [10 Ý kiến thẩm định](10_review.vi.html#errata).

## Thư mục

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Dựng lại: `python3 build/build.py` (chỉ một phần: `python3 build/build.py 03 04`)

## Người làm

Tác giả · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc M-Robo

Thiết lập nhân vật và hình vẽ không được sử dụng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 深度学习设计图纸实验室 01 (DL BLUEPRINT)

助手 **Haru**、实习生 **Moa**·**Sia** 将九种代表性深度学习模型各绘制成一张"设计图纸"并交付，**果蝇研究员**与**算盘宝**将九张图纸汇总审校的实验室讲解系列。版式遵循 [LLM 魔法咒语书](https://adminmrobo.github.io/Automate_prompt_lab/)（终端标题栏 · 像素字体 · 白色背景）。

- 网站：https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html
- 读者：初次接触 AI 的上班族与学生（不懂代码与公式也能读懂）

## 语言

本系列提供韩语原版及六种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版本。若直接打开翻译版网址，则原样打开。
- 在网址末尾加上如 `?lang=en` 即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 图纸目录

| 编号 | 图纸 | 系列 | 绘制 |
|---|---|---|---|
| — | [INDEX](index.zh.html) | 目录 · 图纸阅读方法 | — |
| DL-01 | [FNN · 前馈神经网络](01_fnn.zh.html) | 基本结构 | 助手 Haru |
| DL-02 | [CNN · 卷积神经网络](02_cnn.zh.html) | 基本结构 | 助手 Haru |
| DL-03 | [RNN · 循环神经网络](03_rnn.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-04 | [LSTM · 长短期记忆](04_lstm.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-05 | [GRU · 门控循环单元](05_gru.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-06 | [自编码器](06_autoencoder.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-07 | [DBN · 深度信念网络](07_dbn.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-08 | [GAN · 生成对抗网络](08_gan.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-09 | [Transformer](09_transformer.zh.html) | 基本结构 | 助手 Haru |
| DL-10 | [总览图纸审校](10_review.zh.html) | 审校 | 果蝇研究员 · 算盘宝 |
| 最后一张 | [实战练习室 · 设计委托受理处](practice/index.zh.html) | 练习 | 判定 · 博士 |

一张图纸的顺序：三行摘要 → 登场人物 → 整体结构图（方格 SVG）→ 零件清单 → 为什么这样设计 | 公式交给同事提问（手算）→ 日常·现场 → 实验台 → AI 判断角 → 局限 → 确认测验 → 审校笔记 → 知识索引·本体论包。

## 审校结果摘要

已反映参考资料（「9 Deep Learning Algorithms Every Engineer Should Know」信息图 10 张，未标注作者）中的**修改 7 处 · 补充 4 处**。图画均为重新绘制。详情见 [10 审校意见书](10_review.zh.html#errata)。

## 文件夹

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

重新构建：`python3 build/build.py`（仅部分：`python3 build/build.py 03 04`）

## 制作者

撰文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

角色设定与插图未经版权所有者许可不得使用。

---

<a id="en"></a>

# Deep Learning Blueprint Lab 01 (DL BLUEPRINT)

A lab commentary series in which assistant **Haru**, interns **Moa** and **Sia** each draw nine representative deep learning models as "blueprints", one sheet each, and the **Fruit Fly Researcher** and **AbaBot** review the nine sheets together on one page. The format follows the [LLM Magic Spellbook](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal header · pixel font · white background).

- Site: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html
- Readers: office workers and students new to AI (readable without code or math)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto switch: on first visiting a Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address keeps you there.
- Append `?lang=en` (or the matching code) to the address to open that language directly.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Drawing list

| No. | Sheet | Series | Drawn by |
|---|---|---|---|
| — | [INDEX](index.en.html) | Contents · how to read a sheet | — |
| DL-01 | [FNN · Feedforward neural network](01_fnn.en.html) | Basic structure | Assistant Haru |
| DL-02 | [CNN · Convolutional neural network](02_cnn.en.html) | Basic structure | Assistant Haru |
| DL-03 | [RNN · Recurrent neural network](03_rnn.en.html) | Sequence & memory | Intern Moa |
| DL-04 | [LSTM · Long short-term memory](04_lstm.en.html) | Sequence & memory | Intern Moa |
| DL-05 | [GRU · Gated recurrent unit](05_gru.en.html) | Sequence & memory | Intern Moa |
| DL-06 | [Autoencoder](06_autoencoder.en.html) | Compression & generation | Intern Sia |
| DL-07 | [DBN · Deep belief network](07_dbn.en.html) | Compression & generation | Intern Sia |
| DL-08 | [GAN · Generative adversarial network](08_gan.en.html) | Compression & generation | Intern Sia |
| DL-09 | [Transformer](09_transformer.en.html) | Basic structure | Assistant Haru |
| DL-10 | [Overall blueprint review](10_review.en.html) | Reviewed by | Fruit Fly Researcher · AbaBot |
| Last sheet | [Practice bench · Design request desk](practice/index.en.html) | Practice | Verdict · Doctor |

Order within one sheet: three-line summary → characters → overall structure (grid SVG) → parts list → why this design | a colleague asks the formulas (hand calculation) → everyday & field use → test bench → AI judgment corner → limits → check quiz → review notes → index & ontology bundle.

## Review summary

We applied **7 corrections and 4 additions** from the reference materials (the "9 Deep Learning Algorithms Every Engineer Should Know" infographic, 10 sheets, author not stated). All drawings were newly drawn. Details in [10 Review notes](10_review.en.html#errata).

## Folder

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Rebuild: `python3 build/build.py` (only some: `python3 build/build.py 03 04`)

## Made by

Text · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

Character settings and illustrations may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 深度学习设计图纸实验室 01 (DL BLUEPRINT)

助手 **Haru**、实习生 **Moa**·**Sia** 将九种代表性深度学习模型各绘制成一张"设计图纸"并交付，**果蝇研究员**与**算盘宝**将九张图纸汇总审校的实验室讲解系列。版式遵循 [LLM 魔法咒语书](https://adminmrobo.github.io/Automate_prompt_lab/)（终端标题栏 · 像素字体 · 白色背景）。

- 网站：https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html
- 读者：初次接触 AI 的上班族与学生（不懂代码与公式也能读懂）

## 语言

本系列提供韩语原版及六种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版本。若直接打开翻译版网址，则原样打开。
- 在网址末尾加上如 `?lang=en` 即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 图纸目录

| 编号 | 图纸 | 系列 | 绘制 |
|---|---|---|---|
| — | [INDEX](index.zh.html) | 目录 · 图纸阅读方法 | — |
| DL-01 | [FNN · 前馈神经网络](01_fnn.zh.html) | 基本结构 | 助手 Haru |
| DL-02 | [CNN · 卷积神经网络](02_cnn.zh.html) | 基本结构 | 助手 Haru |
| DL-03 | [RNN · 循环神经网络](03_rnn.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-04 | [LSTM · 长短期记忆](04_lstm.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-05 | [GRU · 门控循环单元](05_gru.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-06 | [自编码器](06_autoencoder.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-07 | [DBN · 深度信念网络](07_dbn.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-08 | [GAN · 生成对抗网络](08_gan.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-09 | [Transformer](09_transformer.zh.html) | 基本结构 | 助手 Haru |
| DL-10 | [总览图纸审校](10_review.zh.html) | 审校 | 果蝇研究员 · 算盘宝 |
| 最后一张 | [实战练习室 · 设计委托受理处](practice/index.zh.html) | 练习 | 判定 · 博士 |

一张图纸的顺序：三行摘要 → 登场人物 → 整体结构图（方格 SVG）→ 零件清单 → 为什么这样设计 | 公式交给同事提问（手算）→ 日常·现场 → 实验台 → AI 判断角 → 局限 → 确认测验 → 审校笔记 → 知识索引·本体论包。

## 审校结果摘要

已反映参考资料（「9 Deep Learning Algorithms Every Engineer Should Know」信息图 10 张，未标注作者）中的**修改 7 处 · 补充 4 处**。图画均为重新绘制。详情见 [10 审校意见书](10_review.zh.html#errata)。

## 文件夹

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

重新构建：`python3 build/build.py`（仅部分：`python3 build/build.py 03 04`）

## 制作者

撰文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

角色设定与插图未经版权所有者许可不得使用。

---

<a id="ja"></a>

# ディープラーニング設計図面研究室 01 (DL BLUEPRINT)

助手 **ハル**、インターン **モア**・**シア** が代表的なディープラーニングモデル9種を一枚ずつ「設計図面」として直接描いて届け、**ショウジョウバエ研究員** と **アバボット** が十枚を一枚にまとめて監修する研究室の解説シリーズです。形式は [LLMの魔法の呪文書](https://adminmrobo.github.io/Automate_prompt_lab/)（ターミナルの頭・ピクセルフォント・白背景）に従います。

- サイト: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html
- 読者: AIを初めて知る会社員・学生（コードや数式を知らなくても読めるように）

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 開く |
|---|---|---|
| 한국어 | `index.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 図面目録

| 番号 | 図面 | 系列 | 作成 |
|---|---|---|---|
| — | [INDEX](index.ja.html) | 目次 · 図面の読み方 | — |
| DL-01 | [FNN · フィードフォワード・ニューラルネットワーク](01_fnn.ja.html) | 基本構造 | 助手ハル |
| DL-02 | [CNN · 畳み込みニューラルネットワーク](02_cnn.ja.html) | 基本構造 | 助手ハル |
| DL-03 | [RNN · 再帰型ニューラルネットワーク](03_rnn.ja.html) | 順序・記憶 | インターンのモア |
| DL-04 | [LSTM · 長短期記憶](04_lstm.ja.html) | 順序・記憶 | インターンのモア |
| DL-05 | [GRU · ゲート付き再帰ユニット](05_gru.ja.html) | 順序・記憶 | インターンのモア |
| DL-06 | [オートエンコーダ](06_autoencoder.ja.html) | 圧縮・生成 | インターンのシア |
| DL-07 | [DBN · 深層信念ネットワーク](07_dbn.ja.html) | 圧縮・生成 | インターンのシア |
| DL-08 | [GAN · 敵対的生成ネットワーク](08_gan.ja.html) | 圧縮・生成 | インターンのシア |
| DL-09 | [トランスフォーマー](09_transformer.ja.html) | 基本構造 | 助手ハル |
| DL-10 | [総括図面の監修](10_review.ja.html) | 監修 | ショウジョウバエ研究員・アバボット |
| 最後の一枚 | [実践演習室 · 設計依頼受付](practice/index.ja.html) | 演習 | 判定 · 博士 |

図面一枚の順序: 3行要約 → 登場人物 → 全体構造図（方眼SVG） → 部品明細 → なぜこの設計 | 数式は仲間が代わりに質問（手計算） → 日常・現場 → 実験台 → AI判断コーナー → 限界 → 確認クイズ → 監修メモ → 索引・オントロジーの束。

## 監修結果の要約

参考資料（「9 Deep Learning Algorithms Every Engineer Should Know」インフォグラフィック10枚、作成者表記なし）から、**直し7件・補足4件**を反映しました。図はすべて新たに描いています。詳しくは [10 監修意見書](10_review.ja.html#errata)。

## フォルダ

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

組み直し: `python3 build/build.py`（一部だけ: `python3 build/build.py 03 04`）

## 作った人

文 · アン・サンソン (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

キャラクター設定・絵は著作権者の許可なく使用できません。

---

<a id="uz"></a>

# Chuqur o‘rganish chizmalari laboratoriyasi 01 (DL BLUEPRINT)

Yordamchi **Haru**, stajyorlar **Moa**·**Sia** asosiy chuqur o‘rganish modellarining 9 turini bir-bir «chizma» qilib topshiradi, **Drosophila tadqiqotchisi** va **AbaBot** esa to‘qqiz varaqni bitta varaqqa jamlab nazorat qiladi. [LLM sehrli buyruqnomasi](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal bosh qismi · piksel shrift · oq fon) uslubiga amal qilinadi.

- Sayt: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html
- Auditoriya: AI ga yangi kirgan xodimlar va talabalar (kod va formulalarni bilmasdan o‘qishi uchun)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxa bilan o‘qiladi.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Chizmalar ro'yxati

| Raqam | Chizma | Oila | Tuzuvchi |
|---|---|---|---|
| — | [INDEX](index.uz.html) | Mundarija · chizmani o‘qish usuli | — |
| DL-01 | [FNN · Feedforward neyron tarmoq](01_fnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-02 | [CNN · Konvolyutsion neyron tarmoq](02_cnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-03 | [RNN · Rekurrent neyron tarmoq](03_rnn.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-04 | [LSTM · Uzoq-qisqa muddatli xotira](04_lstm.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-05 | [GRU · Gate recurrent unit](05_gru.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-06 | [Avtoenkoder](06_autoencoder.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-07 | [DBN · Chuqur ishonch tarmog‘i](07_dbn.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-08 | [GAN · Raqobatlashuvchi generativ tarmoq](08_gan.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-09 | [Transformer](09_transformer.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-10 | [Umumiy chizma nazorati](10_review.uz.html) | Tekshiruv | Meva pashshasi tadqiqotchisi · AbaBot |
| Oxirgi varaq | [Amaliyot xonasi · Loyiha buyurtma qabulxonasi](practice/index.uz.html) | Mashq | Hukm · Doktor |

Bir chizma tartibi: 3 qatorli xulosa → qatnashuvchilar → umumiy tuzilma (katakli SVG) → qismlar ro‘yxati → nega aynan shunday | formulalarni hamkasb so‘raydi (qo‘lda hisob) → kundalik·dala → tajriba stoli → AI hukm burchagi → cheklovlar → tekshiruv testi → nazorat eslatmalari → atamalar indeksi·ontologiya to‘plami.

## Nazorat natijasi xulosasi

Manba ("9 Deep Learning Algorithms Every Engineer Should Know" infografikasi, 10 varaq, muallif ko‘rsatilmagan) bo‘yicha **7 ta tuzatish · 4 ta qo‘shimcha** kiritildi. Rasmlar hammasi qayta chizildi. Batafsil: [10 nazorat xulosasi](10_review.uz.html#errata).

## Papka

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Qayta yig‘ish: `python3 build/build.py` (faqat ba’zilari: `python3 build/build.py 03 04`)

## Muallif

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Qahramon sozlamalari va rasmlar mualliflik huquqi egasining ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория чертежей глубокого обучения 01 (DL BLUEPRINT)

Серия лабораторных разборов, где ассистент **Хару**, стажёрки **Моа** и **Сия** по одному рисуют «чертежи» девяти основных моделей глубокого обучения, а **Дрозофила** и **АбаБот** проверяют все листы вместе. Оформление следует [Магическим заклинаниям LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (шапка терминала · пиксельный шрифт · белый фон).

- Сайт: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html
- Читатели: начинающие офисные работники и студенты (читается без кода и формул)

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 справа внизу. Выбор запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на перевод этого языка. Если вы зашли по адресу перевода, он открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` и т.п.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Список чертежей

| Номер | Чертёж | Серия | Автор |
|---|---|---|---|
| — | [INDEX](index.ru.html) | Оглавление · как читать чертёж | — |
| DL-01 | [FNN · Полносвязная нейросеть](01_fnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-02 | [CNN · Сверточная нейросеть](02_cnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-03 | [RNN · Рекуррентная нейросеть](03_rnn.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-04 | [LSTM · Долгая краткосрочная память](04_lstm.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-05 | [GRU · Управляемый рекуррентный блок](05_gru.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-06 | [Автоэнкодер](06_autoencoder.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-07 | [DBN · Глубокая сеть доверия](07_dbn.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-08 | [GAN · Порождающая состязательная сеть](08_gan.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-09 | [Трансформер](09_transformer.ru.html) | Базовые структуры | Ассистент Хару |
| DL-10 | [Проверка сводного чертежа](10_review.ru.html) | Проверка | Дрозофила · АбаБот |
| Последний лист | [Практикум · Приёмная заявок на проектирование](practice/index.ru.html) | Практика | Оценка · доктор |

Порядок листа: 3 строки → действующие лица → общая схема (сетка SVG) → спецификация деталей → почему такая конструкция | Формулы — коллега задаёт вопросы (ручной расчёт) → повседневность и производство → испытательный стенд → угол суждений ИИ → ограничения → викторина → заметки проверки → указатель знаний и онтология.

## Итоги проверки

По справочному материалу («9 Deep Learning Algorithms Every Engineer Should Know», 10 слайдов, автор не указан) учтены **7 исправлений и 4 дополнения**. Все рисунки нарисованы заново. Подробнее: [10 отчёт проверки](10_review.ru.html#errata).

## Папка

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Пересборка: `python3 build/build.py` (только часть: `python3 build/build.py 03 04`)

## Авторы

Текст · Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Персонажи и иллюстрации нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Phòng nghiên cứu bản vẽ học sâu 01 (DL BLUEPRINT)

Loạt bài giải thích phòng nghiên cứu, trong đó trợ lý **Haru**, thực tập sinh **Moa** và **Sia** tự vẽ chín mô hình học sâu tiêu biểu thành "bản vẽ thiết kế" từng tờ, và **Nhà nghiên cứu Ruồi giấm** cùng **AbaBot** thẩm định chín tờ đó gộp thành một tờ. Định dạng theo [Bùa chú prompt LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (đầu terminal · phông pixel · nền trắng).

- Trang: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html
- Đối tượng: nhân viên văn phòng và sinh viên mới tiếp cận AI (đọc được mà không cần biết code hay công thức)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc ở banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Danh mục bản vẽ

| Số | Bản vẽ | Họ | Soạn |
|---|---|---|---|
| — | [INDEX](index.vi.html) | Mục lục · Cách đọc bản vẽ | — |
| DL-01 | [FNN · Mạng nơ-ron truyền thẳng](01_fnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-02 | [CNN · Mạng nơ-ron tích chập](02_cnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-03 | [RNN · Mạng nơ-ron hồi quy](03_rnn.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-04 | [LSTM · Ghi nhớ dài-ngắn](04_lstm.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-05 | [GRU · Đơn vị hồi quy có cổng](05_gru.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-06 | [Autoencoder](06_autoencoder.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-07 | [DBN · Mạng niềm tin sâu](07_dbn.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-08 | [GAN · Mạng đối nghịch sinh](08_gan.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-09 | [Transformer](09_transformer.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-10 | [Thẩm định bản vẽ tổng hợp](10_review.vi.html) | Thẩm định | Nhà nghiên cứu Ruồi giấm · AbaBot |
| Trang cuối | [Phòng luyện tập · Tiếp nhận yêu cầu thiết kế](practice/index.vi.html) | Luyện tập | Phán quyết · Tiến sĩ |

Thứ tự một bản vẽ: tóm tắt 3 dòng → nhân vật → sơ đồ tổng thể (SVG lưới) → bảng linh kiện → vì sao thiết kế này | công thức do đồng nghiệp hỏi (tính tay) → đời sống·hiện trường → bàn thí nghiệm → góc phán đoán AI → hạn chế → câu đố kiểm tra → ghi chú thẩm định → chỉ mục tri thức·gói ontology.

## Tóm tắt thẩm định

Đã phản ánh **7 chỗ sửa · 4 chỗ bổ sung** từ tài liệu tham khảo (infographic 10 trang "9 Deep Learning Algorithms Every Engineer Should Know", không ghi tác giả). Tất cả hình đều vẽ mới. Chi tiết xem [10 Ý kiến thẩm định](10_review.vi.html#errata).

## Thư mục

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Dựng lại: `python3 build/build.py` (chỉ một phần: `python3 build/build.py 03 04`)

## Người làm

Tác giả · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc M-Robo

Thiết lập nhân vật và hình vẽ không được sử dụng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# ディープラーニング設計図面研究室 01 (DL BLUEPRINT)

助手 **ハル**、インターン **モア**・**シア** が代表的なディープラーニングモデル9種を一枚ずつ「設計図面」として直接描いて届け、**ショウジョウバエ研究員** と **アバボット** が十枚を一枚にまとめて監修する研究室の解説シリーズです。形式は [LLMの魔法の呪文書](https://adminmrobo.github.io/Automate_prompt_lab/)（ターミナルの頭・ピクセルフォント・白背景）に従います。

- サイト: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html
- 読者: AIを初めて知る会社員・学生（コードや数式を知らなくても読めるように）

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 開く |
|---|---|---|
| 한국어 | `index.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 図面目録

| 番号 | 図面 | 系列 | 作成 |
|---|---|---|---|
| — | [INDEX](index.ja.html) | 目次 · 図面の読み方 | — |
| DL-01 | [FNN · フィードフォワード・ニューラルネットワーク](01_fnn.ja.html) | 基本構造 | 助手ハル |
| DL-02 | [CNN · 畳み込みニューラルネットワーク](02_cnn.ja.html) | 基本構造 | 助手ハル |
| DL-03 | [RNN · 再帰型ニューラルネットワーク](03_rnn.ja.html) | 順序・記憶 | インターンのモア |
| DL-04 | [LSTM · 長短期記憶](04_lstm.ja.html) | 順序・記憶 | インターンのモア |
| DL-05 | [GRU · ゲート付き再帰ユニット](05_gru.ja.html) | 順序・記憶 | インターンのモア |
| DL-06 | [オートエンコーダ](06_autoencoder.ja.html) | 圧縮・生成 | インターンのシア |
| DL-07 | [DBN · 深層信念ネットワーク](07_dbn.ja.html) | 圧縮・生成 | インターンのシア |
| DL-08 | [GAN · 敵対的生成ネットワーク](08_gan.ja.html) | 圧縮・生成 | インターンのシア |
| DL-09 | [トランスフォーマー](09_transformer.ja.html) | 基本構造 | 助手ハル |
| DL-10 | [総括図面の監修](10_review.ja.html) | 監修 | ショウジョウバエ研究員・アバボット |
| 最後の一枚 | [実践演習室 · 設計依頼受付](practice/index.ja.html) | 演習 | 判定 · 博士 |

図面一枚の順序: 3行要約 → 登場人物 → 全体構造図（方眼SVG） → 部品明細 → なぜこの設計 | 数式は仲間が代わりに質問（手計算） → 日常・現場 → 実験台 → AI判断コーナー → 限界 → 確認クイズ → 監修メモ → 索引・オントロジーの束。

## 監修結果の要約

参考資料（「9 Deep Learning Algorithms Every Engineer Should Know」インフォグラフィック10枚、作成者表記なし）から、**直し7件・補足4件**を反映しました。図はすべて新たに描いています。詳しくは [10 監修意見書](10_review.ja.html#errata)。

## フォルダ

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

組み直し: `python3 build/build.py`（一部だけ: `python3 build/build.py 03 04`）

## 作った人

文 · アン・サンソン (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

キャラクター設定・絵は著作権者の許可なく使用できません。

---

<a id="en"></a>

# Deep Learning Blueprint Lab 01 (DL BLUEPRINT)

A lab commentary series in which assistant **Haru**, interns **Moa** and **Sia** each draw nine representative deep learning models as "blueprints", one sheet each, and the **Fruit Fly Researcher** and **AbaBot** review the nine sheets together on one page. The format follows the [LLM Magic Spellbook](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal header · pixel font · white background).

- Site: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html
- Readers: office workers and students new to AI (readable without code or math)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto switch: on first visiting a Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address keeps you there.
- Append `?lang=en` (or the matching code) to the address to open that language directly.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Drawing list

| No. | Sheet | Series | Drawn by |
|---|---|---|---|
| — | [INDEX](index.en.html) | Contents · how to read a sheet | — |
| DL-01 | [FNN · Feedforward neural network](01_fnn.en.html) | Basic structure | Assistant Haru |
| DL-02 | [CNN · Convolutional neural network](02_cnn.en.html) | Basic structure | Assistant Haru |
| DL-03 | [RNN · Recurrent neural network](03_rnn.en.html) | Sequence & memory | Intern Moa |
| DL-04 | [LSTM · Long short-term memory](04_lstm.en.html) | Sequence & memory | Intern Moa |
| DL-05 | [GRU · Gated recurrent unit](05_gru.en.html) | Sequence & memory | Intern Moa |
| DL-06 | [Autoencoder](06_autoencoder.en.html) | Compression & generation | Intern Sia |
| DL-07 | [DBN · Deep belief network](07_dbn.en.html) | Compression & generation | Intern Sia |
| DL-08 | [GAN · Generative adversarial network](08_gan.en.html) | Compression & generation | Intern Sia |
| DL-09 | [Transformer](09_transformer.en.html) | Basic structure | Assistant Haru |
| DL-10 | [Overall blueprint review](10_review.en.html) | Reviewed by | Fruit Fly Researcher · AbaBot |
| Last sheet | [Practice bench · Design request desk](practice/index.en.html) | Practice | Verdict · Doctor |

Order within one sheet: three-line summary → characters → overall structure (grid SVG) → parts list → why this design | a colleague asks the formulas (hand calculation) → everyday & field use → test bench → AI judgment corner → limits → check quiz → review notes → index & ontology bundle.

## Review summary

We applied **7 corrections and 4 additions** from the reference materials (the "9 Deep Learning Algorithms Every Engineer Should Know" infographic, 10 sheets, author not stated). All drawings were newly drawn. Details in [10 Review notes](10_review.en.html#errata).

## Folder

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Rebuild: `python3 build/build.py` (only some: `python3 build/build.py 03 04`)

## Made by

Text · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

Character settings and illustrations may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 深度学习设计图纸实验室 01 (DL BLUEPRINT)

助手 **Haru**、实习生 **Moa**·**Sia** 将九种代表性深度学习模型各绘制成一张"设计图纸"并交付，**果蝇研究员**与**算盘宝**将九张图纸汇总审校的实验室讲解系列。版式遵循 [LLM 魔法咒语书](https://adminmrobo.github.io/Automate_prompt_lab/)（终端标题栏 · 像素字体 · 白色背景）。

- 网站：https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html
- 读者：初次接触 AI 的上班族与学生（不懂代码与公式也能读懂）

## 语言

本系列提供韩语原版及六种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版本。若直接打开翻译版网址，则原样打开。
- 在网址末尾加上如 `?lang=en` 即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 图纸目录

| 编号 | 图纸 | 系列 | 绘制 |
|---|---|---|---|
| — | [INDEX](index.zh.html) | 目录 · 图纸阅读方法 | — |
| DL-01 | [FNN · 前馈神经网络](01_fnn.zh.html) | 基本结构 | 助手 Haru |
| DL-02 | [CNN · 卷积神经网络](02_cnn.zh.html) | 基本结构 | 助手 Haru |
| DL-03 | [RNN · 循环神经网络](03_rnn.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-04 | [LSTM · 长短期记忆](04_lstm.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-05 | [GRU · 门控循环单元](05_gru.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-06 | [自编码器](06_autoencoder.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-07 | [DBN · 深度信念网络](07_dbn.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-08 | [GAN · 生成对抗网络](08_gan.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-09 | [Transformer](09_transformer.zh.html) | 基本结构 | 助手 Haru |
| DL-10 | [总览图纸审校](10_review.zh.html) | 审校 | 果蝇研究员 · 算盘宝 |
| 最后一张 | [实战练习室 · 设计委托受理处](practice/index.zh.html) | 练习 | 判定 · 博士 |

一张图纸的顺序：三行摘要 → 登场人物 → 整体结构图（方格 SVG）→ 零件清单 → 为什么这样设计 | 公式交给同事提问（手算）→ 日常·现场 → 实验台 → AI 判断角 → 局限 → 确认测验 → 审校笔记 → 知识索引·本体论包。

## 审校结果摘要

已反映参考资料（「9 Deep Learning Algorithms Every Engineer Should Know」信息图 10 张，未标注作者）中的**修改 7 处 · 补充 4 处**。图画均为重新绘制。详情见 [10 审校意见书](10_review.zh.html#errata)。

## 文件夹

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

重新构建：`python3 build/build.py`（仅部分：`python3 build/build.py 03 04`）

## 制作者

撰文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

角色设定与插图未经版权所有者许可不得使用。

---

<a id="ja"></a>

# ディープラーニング設計図面研究室 01 (DL BLUEPRINT)

助手 **ハル**、インターン **モア**・**シア** が代表的なディープラーニングモデル9種を一枚ずつ「設計図面」として直接描いて届け、**ショウジョウバエ研究員** と **アバボット** が十枚を一枚にまとめて監修する研究室の解説シリーズです。形式は [LLMの魔法の呪文書](https://adminmrobo.github.io/Automate_prompt_lab/)（ターミナルの頭・ピクセルフォント・白背景）に従います。

- サイト: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html
- 読者: AIを初めて知る会社員・学生（コードや数式を知らなくても読めるように）

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 開く |
|---|---|---|
| 한국어 | `index.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 図面目録

| 番号 | 図面 | 系列 | 作成 |
|---|---|---|---|
| — | [INDEX](index.ja.html) | 目次 · 図面の読み方 | — |
| DL-01 | [FNN · フィードフォワード・ニューラルネットワーク](01_fnn.ja.html) | 基本構造 | 助手ハル |
| DL-02 | [CNN · 畳み込みニューラルネットワーク](02_cnn.ja.html) | 基本構造 | 助手ハル |
| DL-03 | [RNN · 再帰型ニューラルネットワーク](03_rnn.ja.html) | 順序・記憶 | インターンのモア |
| DL-04 | [LSTM · 長短期記憶](04_lstm.ja.html) | 順序・記憶 | インターンのモア |
| DL-05 | [GRU · ゲート付き再帰ユニット](05_gru.ja.html) | 順序・記憶 | インターンのモア |
| DL-06 | [オートエンコーダ](06_autoencoder.ja.html) | 圧縮・生成 | インターンのシア |
| DL-07 | [DBN · 深層信念ネットワーク](07_dbn.ja.html) | 圧縮・生成 | インターンのシア |
| DL-08 | [GAN · 敵対的生成ネットワーク](08_gan.ja.html) | 圧縮・生成 | インターンのシア |
| DL-09 | [トランスフォーマー](09_transformer.ja.html) | 基本構造 | 助手ハル |
| DL-10 | [総括図面の監修](10_review.ja.html) | 監修 | ショウジョウバエ研究員・アバボット |
| 最後の一枚 | [実践演習室 · 設計依頼受付](practice/index.ja.html) | 演習 | 判定 · 博士 |

図面一枚の順序: 3行要約 → 登場人物 → 全体構造図（方眼SVG） → 部品明細 → なぜこの設計 | 数式は仲間が代わりに質問（手計算） → 日常・現場 → 実験台 → AI判断コーナー → 限界 → 確認クイズ → 監修メモ → 索引・オントロジーの束。

## 監修結果の要約

参考資料（「9 Deep Learning Algorithms Every Engineer Should Know」インフォグラフィック10枚、作成者表記なし）から、**直し7件・補足4件**を反映しました。図はすべて新たに描いています。詳しくは [10 監修意見書](10_review.ja.html#errata)。

## フォルダ

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

組み直し: `python3 build/build.py`（一部だけ: `python3 build/build.py 03 04`）

## 作った人

文 · アン・サンソン (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

キャラクター設定・絵は著作権者の許可なく使用できません。

---

<a id="uz"></a>

# Chuqur o‘rganish chizmalari laboratoriyasi 01 (DL BLUEPRINT)

Yordamchi **Haru**, stajyorlar **Moa**·**Sia** asosiy chuqur o‘rganish modellarining 9 turini bir-bir «chizma» qilib topshiradi, **Drosophila tadqiqotchisi** va **AbaBot** esa to‘qqiz varaqni bitta varaqqa jamlab nazorat qiladi. [LLM sehrli buyruqnomasi](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal bosh qismi · piksel shrift · oq fon) uslubiga amal qilinadi.

- Sayt: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html
- Auditoriya: AI ga yangi kirgan xodimlar va talabalar (kod va formulalarni bilmasdan o‘qishi uchun)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxa bilan o‘qiladi.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Chizmalar ro'yxati

| Raqam | Chizma | Oila | Tuzuvchi |
|---|---|---|---|
| — | [INDEX](index.uz.html) | Mundarija · chizmani o‘qish usuli | — |
| DL-01 | [FNN · Feedforward neyron tarmoq](01_fnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-02 | [CNN · Konvolyutsion neyron tarmoq](02_cnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-03 | [RNN · Rekurrent neyron tarmoq](03_rnn.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-04 | [LSTM · Uzoq-qisqa muddatli xotira](04_lstm.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-05 | [GRU · Gate recurrent unit](05_gru.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-06 | [Avtoenkoder](06_autoencoder.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-07 | [DBN · Chuqur ishonch tarmog‘i](07_dbn.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-08 | [GAN · Raqobatlashuvchi generativ tarmoq](08_gan.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-09 | [Transformer](09_transformer.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-10 | [Umumiy chizma nazorati](10_review.uz.html) | Tekshiruv | Meva pashshasi tadqiqotchisi · AbaBot |
| Oxirgi varaq | [Amaliyot xonasi · Loyiha buyurtma qabulxonasi](practice/index.uz.html) | Mashq | Hukm · Doktor |

Bir chizma tartibi: 3 qatorli xulosa → qatnashuvchilar → umumiy tuzilma (katakli SVG) → qismlar ro‘yxati → nega aynan shunday | formulalarni hamkasb so‘raydi (qo‘lda hisob) → kundalik·dala → tajriba stoli → AI hukm burchagi → cheklovlar → tekshiruv testi → nazorat eslatmalari → atamalar indeksi·ontologiya to‘plami.

## Nazorat natijasi xulosasi

Manba ("9 Deep Learning Algorithms Every Engineer Should Know" infografikasi, 10 varaq, muallif ko‘rsatilmagan) bo‘yicha **7 ta tuzatish · 4 ta qo‘shimcha** kiritildi. Rasmlar hammasi qayta chizildi. Batafsil: [10 nazorat xulosasi](10_review.uz.html#errata).

## Papka

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Qayta yig‘ish: `python3 build/build.py` (faqat ba’zilari: `python3 build/build.py 03 04`)

## Muallif

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Qahramon sozlamalari va rasmlar mualliflik huquqi egasining ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория чертежей глубокого обучения 01 (DL BLUEPRINT)

Серия лабораторных разборов, где ассистент **Хару**, стажёрки **Моа** и **Сия** по одному рисуют «чертежи» девяти основных моделей глубокого обучения, а **Дрозофила** и **АбаБот** проверяют все листы вместе. Оформление следует [Магическим заклинаниям LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (шапка терминала · пиксельный шрифт · белый фон).

- Сайт: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html
- Читатели: начинающие офисные работники и студенты (читается без кода и формул)

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 справа внизу. Выбор запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на перевод этого языка. Если вы зашли по адресу перевода, он открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` и т.п.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Список чертежей

| Номер | Чертёж | Серия | Автор |
|---|---|---|---|
| — | [INDEX](index.ru.html) | Оглавление · как читать чертёж | — |
| DL-01 | [FNN · Полносвязная нейросеть](01_fnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-02 | [CNN · Сверточная нейросеть](02_cnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-03 | [RNN · Рекуррентная нейросеть](03_rnn.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-04 | [LSTM · Долгая краткосрочная память](04_lstm.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-05 | [GRU · Управляемый рекуррентный блок](05_gru.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-06 | [Автоэнкодер](06_autoencoder.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-07 | [DBN · Глубокая сеть доверия](07_dbn.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-08 | [GAN · Порождающая состязательная сеть](08_gan.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-09 | [Трансформер](09_transformer.ru.html) | Базовые структуры | Ассистент Хару |
| DL-10 | [Проверка сводного чертежа](10_review.ru.html) | Проверка | Дрозофила · АбаБот |
| Последний лист | [Практикум · Приёмная заявок на проектирование](practice/index.ru.html) | Практика | Оценка · доктор |

Порядок листа: 3 строки → действующие лица → общая схема (сетка SVG) → спецификация деталей → почему такая конструкция | Формулы — коллега задаёт вопросы (ручной расчёт) → повседневность и производство → испытательный стенд → угол суждений ИИ → ограничения → викторина → заметки проверки → указатель знаний и онтология.

## Итоги проверки

По справочному материалу («9 Deep Learning Algorithms Every Engineer Should Know», 10 слайдов, автор не указан) учтены **7 исправлений и 4 дополнения**. Все рисунки нарисованы заново. Подробнее: [10 отчёт проверки](10_review.ru.html#errata).

## Папка

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Пересборка: `python3 build/build.py` (только часть: `python3 build/build.py 03 04`)

## Авторы

Текст · Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Персонажи и иллюстрации нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Phòng nghiên cứu bản vẽ học sâu 01 (DL BLUEPRINT)

Loạt bài giải thích phòng nghiên cứu, trong đó trợ lý **Haru**, thực tập sinh **Moa** và **Sia** tự vẽ chín mô hình học sâu tiêu biểu thành "bản vẽ thiết kế" từng tờ, và **Nhà nghiên cứu Ruồi giấm** cùng **AbaBot** thẩm định chín tờ đó gộp thành một tờ. Định dạng theo [Bùa chú prompt LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (đầu terminal · phông pixel · nền trắng).

- Trang: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html
- Đối tượng: nhân viên văn phòng và sinh viên mới tiếp cận AI (đọc được mà không cần biết code hay công thức)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc ở banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Danh mục bản vẽ

| Số | Bản vẽ | Họ | Soạn |
|---|---|---|---|
| — | [INDEX](index.vi.html) | Mục lục · Cách đọc bản vẽ | — |
| DL-01 | [FNN · Mạng nơ-ron truyền thẳng](01_fnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-02 | [CNN · Mạng nơ-ron tích chập](02_cnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-03 | [RNN · Mạng nơ-ron hồi quy](03_rnn.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-04 | [LSTM · Ghi nhớ dài-ngắn](04_lstm.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-05 | [GRU · Đơn vị hồi quy có cổng](05_gru.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-06 | [Autoencoder](06_autoencoder.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-07 | [DBN · Mạng niềm tin sâu](07_dbn.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-08 | [GAN · Mạng đối nghịch sinh](08_gan.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-09 | [Transformer](09_transformer.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-10 | [Thẩm định bản vẽ tổng hợp](10_review.vi.html) | Thẩm định | Nhà nghiên cứu Ruồi giấm · AbaBot |
| Trang cuối | [Phòng luyện tập · Tiếp nhận yêu cầu thiết kế](practice/index.vi.html) | Luyện tập | Phán quyết · Tiến sĩ |

Thứ tự một bản vẽ: tóm tắt 3 dòng → nhân vật → sơ đồ tổng thể (SVG lưới) → bảng linh kiện → vì sao thiết kế này | công thức do đồng nghiệp hỏi (tính tay) → đời sống·hiện trường → bàn thí nghiệm → góc phán đoán AI → hạn chế → câu đố kiểm tra → ghi chú thẩm định → chỉ mục tri thức·gói ontology.

## Tóm tắt thẩm định

Đã phản ánh **7 chỗ sửa · 4 chỗ bổ sung** từ tài liệu tham khảo (infographic 10 trang "9 Deep Learning Algorithms Every Engineer Should Know", không ghi tác giả). Tất cả hình đều vẽ mới. Chi tiết xem [10 Ý kiến thẩm định](10_review.vi.html#errata).

## Thư mục

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Dựng lại: `python3 build/build.py` (chỉ một phần: `python3 build/build.py 03 04`)

## Người làm

Tác giả · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc M-Robo

Thiết lập nhân vật và hình vẽ không được sử dụng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Chuqur o‘rganish chizmalari laboratoriyasi 01 (DL BLUEPRINT)

Yordamchi **Haru**, stajyorlar **Moa**·**Sia** asosiy chuqur o‘rganish modellarining 9 turini bir-bir «chizma» qilib topshiradi, **Drosophila tadqiqotchisi** va **AbaBot** esa to‘qqiz varaqni bitta varaqqa jamlab nazorat qiladi. [LLM sehrli buyruqnomasi](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal bosh qismi · piksel shrift · oq fon) uslubiga amal qilinadi.

- Sayt: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html
- Auditoriya: AI ga yangi kirgan xodimlar va talabalar (kod va formulalarni bilmasdan o‘qishi uchun)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxa bilan o‘qiladi.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Chizmalar ro'yxati

| Raqam | Chizma | Oila | Tuzuvchi |
|---|---|---|---|
| — | [INDEX](index.uz.html) | Mundarija · chizmani o‘qish usuli | — |
| DL-01 | [FNN · Feedforward neyron tarmoq](01_fnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-02 | [CNN · Konvolyutsion neyron tarmoq](02_cnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-03 | [RNN · Rekurrent neyron tarmoq](03_rnn.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-04 | [LSTM · Uzoq-qisqa muddatli xotira](04_lstm.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-05 | [GRU · Gate recurrent unit](05_gru.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-06 | [Avtoenkoder](06_autoencoder.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-07 | [DBN · Chuqur ishonch tarmog‘i](07_dbn.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-08 | [GAN · Raqobatlashuvchi generativ tarmoq](08_gan.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-09 | [Transformer](09_transformer.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-10 | [Umumiy chizma nazorati](10_review.uz.html) | Tekshiruv | Meva pashshasi tadqiqotchisi · AbaBot |
| Oxirgi varaq | [Amaliyot xonasi · Loyiha buyurtma qabulxonasi](practice/index.uz.html) | Mashq | Hukm · Doktor |

Bir chizma tartibi: 3 qatorli xulosa → qatnashuvchilar → umumiy tuzilma (katakli SVG) → qismlar ro‘yxati → nega aynan shunday | formulalarni hamkasb so‘raydi (qo‘lda hisob) → kundalik·dala → tajriba stoli → AI hukm burchagi → cheklovlar → tekshiruv testi → nazorat eslatmalari → atamalar indeksi·ontologiya to‘plami.

## Nazorat natijasi xulosasi

Manba ("9 Deep Learning Algorithms Every Engineer Should Know" infografikasi, 10 varaq, muallif ko‘rsatilmagan) bo‘yicha **7 ta tuzatish · 4 ta qo‘shimcha** kiritildi. Rasmlar hammasi qayta chizildi. Batafsil: [10 nazorat xulosasi](10_review.uz.html#errata).

## Papka

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Qayta yig‘ish: `python3 build/build.py` (faqat ba’zilari: `python3 build/build.py 03 04`)

## Muallif

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Qahramon sozlamalari va rasmlar mualliflik huquqi egasining ruxsatisiz ishlatilishi mumkin emas.

---

<a id="en"></a>

# Deep Learning Blueprint Lab 01 (DL BLUEPRINT)

A lab commentary series in which assistant **Haru**, interns **Moa** and **Sia** each draw nine representative deep learning models as "blueprints", one sheet each, and the **Fruit Fly Researcher** and **AbaBot** review the nine sheets together on one page. The format follows the [LLM Magic Spellbook](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal header · pixel font · white background).

- Site: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html
- Readers: office workers and students new to AI (readable without code or math)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto switch: on first visiting a Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address keeps you there.
- Append `?lang=en` (or the matching code) to the address to open that language directly.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Drawing list

| No. | Sheet | Series | Drawn by |
|---|---|---|---|
| — | [INDEX](index.en.html) | Contents · how to read a sheet | — |
| DL-01 | [FNN · Feedforward neural network](01_fnn.en.html) | Basic structure | Assistant Haru |
| DL-02 | [CNN · Convolutional neural network](02_cnn.en.html) | Basic structure | Assistant Haru |
| DL-03 | [RNN · Recurrent neural network](03_rnn.en.html) | Sequence & memory | Intern Moa |
| DL-04 | [LSTM · Long short-term memory](04_lstm.en.html) | Sequence & memory | Intern Moa |
| DL-05 | [GRU · Gated recurrent unit](05_gru.en.html) | Sequence & memory | Intern Moa |
| DL-06 | [Autoencoder](06_autoencoder.en.html) | Compression & generation | Intern Sia |
| DL-07 | [DBN · Deep belief network](07_dbn.en.html) | Compression & generation | Intern Sia |
| DL-08 | [GAN · Generative adversarial network](08_gan.en.html) | Compression & generation | Intern Sia |
| DL-09 | [Transformer](09_transformer.en.html) | Basic structure | Assistant Haru |
| DL-10 | [Overall blueprint review](10_review.en.html) | Reviewed by | Fruit Fly Researcher · AbaBot |
| Last sheet | [Practice bench · Design request desk](practice/index.en.html) | Practice | Verdict · Doctor |

Order within one sheet: three-line summary → characters → overall structure (grid SVG) → parts list → why this design | a colleague asks the formulas (hand calculation) → everyday & field use → test bench → AI judgment corner → limits → check quiz → review notes → index & ontology bundle.

## Review summary

We applied **7 corrections and 4 additions** from the reference materials (the "9 Deep Learning Algorithms Every Engineer Should Know" infographic, 10 sheets, author not stated). All drawings were newly drawn. Details in [10 Review notes](10_review.en.html#errata).

## Folder

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Rebuild: `python3 build/build.py` (only some: `python3 build/build.py 03 04`)

## Made by

Text · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

Character settings and illustrations may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 深度学习设计图纸实验室 01 (DL BLUEPRINT)

助手 **Haru**、实习生 **Moa**·**Sia** 将九种代表性深度学习模型各绘制成一张"设计图纸"并交付，**果蝇研究员**与**算盘宝**将九张图纸汇总审校的实验室讲解系列。版式遵循 [LLM 魔法咒语书](https://adminmrobo.github.io/Automate_prompt_lab/)（终端标题栏 · 像素字体 · 白色背景）。

- 网站：https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html
- 读者：初次接触 AI 的上班族与学生（不懂代码与公式也能读懂）

## 语言

本系列提供韩语原版及六种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版本。若直接打开翻译版网址，则原样打开。
- 在网址末尾加上如 `?lang=en` 即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 图纸目录

| 编号 | 图纸 | 系列 | 绘制 |
|---|---|---|---|
| — | [INDEX](index.zh.html) | 目录 · 图纸阅读方法 | — |
| DL-01 | [FNN · 前馈神经网络](01_fnn.zh.html) | 基本结构 | 助手 Haru |
| DL-02 | [CNN · 卷积神经网络](02_cnn.zh.html) | 基本结构 | 助手 Haru |
| DL-03 | [RNN · 循环神经网络](03_rnn.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-04 | [LSTM · 长短期记忆](04_lstm.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-05 | [GRU · 门控循环单元](05_gru.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-06 | [自编码器](06_autoencoder.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-07 | [DBN · 深度信念网络](07_dbn.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-08 | [GAN · 生成对抗网络](08_gan.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-09 | [Transformer](09_transformer.zh.html) | 基本结构 | 助手 Haru |
| DL-10 | [总览图纸审校](10_review.zh.html) | 审校 | 果蝇研究员 · 算盘宝 |
| 最后一张 | [实战练习室 · 设计委托受理处](practice/index.zh.html) | 练习 | 判定 · 博士 |

一张图纸的顺序：三行摘要 → 登场人物 → 整体结构图（方格 SVG）→ 零件清单 → 为什么这样设计 | 公式交给同事提问（手算）→ 日常·现场 → 实验台 → AI 判断角 → 局限 → 确认测验 → 审校笔记 → 知识索引·本体论包。

## 审校结果摘要

已反映参考资料（「9 Deep Learning Algorithms Every Engineer Should Know」信息图 10 张，未标注作者）中的**修改 7 处 · 补充 4 处**。图画均为重新绘制。详情见 [10 审校意见书](10_review.zh.html#errata)。

## 文件夹

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

重新构建：`python3 build/build.py`（仅部分：`python3 build/build.py 03 04`）

## 制作者

撰文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

角色设定与插图未经版权所有者许可不得使用。

---

<a id="ja"></a>

# ディープラーニング設計図面研究室 01 (DL BLUEPRINT)

助手 **ハル**、インターン **モア**・**シア** が代表的なディープラーニングモデル9種を一枚ずつ「設計図面」として直接描いて届け、**ショウジョウバエ研究員** と **アバボット** が十枚を一枚にまとめて監修する研究室の解説シリーズです。形式は [LLMの魔法の呪文書](https://adminmrobo.github.io/Automate_prompt_lab/)（ターミナルの頭・ピクセルフォント・白背景）に従います。

- サイト: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html
- 読者: AIを初めて知る会社員・学生（コードや数式を知らなくても読めるように）

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 開く |
|---|---|---|
| 한국어 | `index.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 図面目録

| 番号 | 図面 | 系列 | 作成 |
|---|---|---|---|
| — | [INDEX](index.ja.html) | 目次 · 図面の読み方 | — |
| DL-01 | [FNN · フィードフォワード・ニューラルネットワーク](01_fnn.ja.html) | 基本構造 | 助手ハル |
| DL-02 | [CNN · 畳み込みニューラルネットワーク](02_cnn.ja.html) | 基本構造 | 助手ハル |
| DL-03 | [RNN · 再帰型ニューラルネットワーク](03_rnn.ja.html) | 順序・記憶 | インターンのモア |
| DL-04 | [LSTM · 長短期記憶](04_lstm.ja.html) | 順序・記憶 | インターンのモア |
| DL-05 | [GRU · ゲート付き再帰ユニット](05_gru.ja.html) | 順序・記憶 | インターンのモア |
| DL-06 | [オートエンコーダ](06_autoencoder.ja.html) | 圧縮・生成 | インターンのシア |
| DL-07 | [DBN · 深層信念ネットワーク](07_dbn.ja.html) | 圧縮・生成 | インターンのシア |
| DL-08 | [GAN · 敵対的生成ネットワーク](08_gan.ja.html) | 圧縮・生成 | インターンのシア |
| DL-09 | [トランスフォーマー](09_transformer.ja.html) | 基本構造 | 助手ハル |
| DL-10 | [総括図面の監修](10_review.ja.html) | 監修 | ショウジョウバエ研究員・アバボット |
| 最後の一枚 | [実践演習室 · 設計依頼受付](practice/index.ja.html) | 演習 | 判定 · 博士 |

図面一枚の順序: 3行要約 → 登場人物 → 全体構造図（方眼SVG） → 部品明細 → なぜこの設計 | 数式は仲間が代わりに質問（手計算） → 日常・現場 → 実験台 → AI判断コーナー → 限界 → 確認クイズ → 監修メモ → 索引・オントロジーの束。

## 監修結果の要約

参考資料（「9 Deep Learning Algorithms Every Engineer Should Know」インフォグラフィック10枚、作成者表記なし）から、**直し7件・補足4件**を反映しました。図はすべて新たに描いています。詳しくは [10 監修意見書](10_review.ja.html#errata)。

## フォルダ

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

組み直し: `python3 build/build.py`（一部だけ: `python3 build/build.py 03 04`）

## 作った人

文 · アン・サンソン (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

キャラクター設定・絵は著作権者の許可なく使用できません。

---

<a id="uz"></a>

# Chuqur o‘rganish chizmalari laboratoriyasi 01 (DL BLUEPRINT)

Yordamchi **Haru**, stajyorlar **Moa**·**Sia** asosiy chuqur o‘rganish modellarining 9 turini bir-bir «chizma» qilib topshiradi, **Drosophila tadqiqotchisi** va **AbaBot** esa to‘qqiz varaqni bitta varaqqa jamlab nazorat qiladi. [LLM sehrli buyruqnomasi](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal bosh qismi · piksel shrift · oq fon) uslubiga amal qilinadi.

- Sayt: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html
- Auditoriya: AI ga yangi kirgan xodimlar va talabalar (kod va formulalarni bilmasdan o‘qishi uchun)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxa bilan o‘qiladi.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Chizmalar ro'yxati

| Raqam | Chizma | Oila | Tuzuvchi |
|---|---|---|---|
| — | [INDEX](index.uz.html) | Mundarija · chizmani o‘qish usuli | — |
| DL-01 | [FNN · Feedforward neyron tarmoq](01_fnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-02 | [CNN · Konvolyutsion neyron tarmoq](02_cnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-03 | [RNN · Rekurrent neyron tarmoq](03_rnn.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-04 | [LSTM · Uzoq-qisqa muddatli xotira](04_lstm.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-05 | [GRU · Gate recurrent unit](05_gru.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-06 | [Avtoenkoder](06_autoencoder.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-07 | [DBN · Chuqur ishonch tarmog‘i](07_dbn.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-08 | [GAN · Raqobatlashuvchi generativ tarmoq](08_gan.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-09 | [Transformer](09_transformer.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-10 | [Umumiy chizma nazorati](10_review.uz.html) | Tekshiruv | Meva pashshasi tadqiqotchisi · AbaBot |
| Oxirgi varaq | [Amaliyot xonasi · Loyiha buyurtma qabulxonasi](practice/index.uz.html) | Mashq | Hukm · Doktor |

Bir chizma tartibi: 3 qatorli xulosa → qatnashuvchilar → umumiy tuzilma (katakli SVG) → qismlar ro‘yxati → nega aynan shunday | formulalarni hamkasb so‘raydi (qo‘lda hisob) → kundalik·dala → tajriba stoli → AI hukm burchagi → cheklovlar → tekshiruv testi → nazorat eslatmalari → atamalar indeksi·ontologiya to‘plami.

## Nazorat natijasi xulosasi

Manba ("9 Deep Learning Algorithms Every Engineer Should Know" infografikasi, 10 varaq, muallif ko‘rsatilmagan) bo‘yicha **7 ta tuzatish · 4 ta qo‘shimcha** kiritildi. Rasmlar hammasi qayta chizildi. Batafsil: [10 nazorat xulosasi](10_review.uz.html#errata).

## Papka

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Qayta yig‘ish: `python3 build/build.py` (faqat ba’zilari: `python3 build/build.py 03 04`)

## Muallif

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Qahramon sozlamalari va rasmlar mualliflik huquqi egasining ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория чертежей глубокого обучения 01 (DL BLUEPRINT)

Серия лабораторных разборов, где ассистент **Хару**, стажёрки **Моа** и **Сия** по одному рисуют «чертежи» девяти основных моделей глубокого обучения, а **Дрозофила** и **АбаБот** проверяют все листы вместе. Оформление следует [Магическим заклинаниям LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (шапка терминала · пиксельный шрифт · белый фон).

- Сайт: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html
- Читатели: начинающие офисные работники и студенты (читается без кода и формул)

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 справа внизу. Выбор запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на перевод этого языка. Если вы зашли по адресу перевода, он открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` и т.п.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Список чертежей

| Номер | Чертёж | Серия | Автор |
|---|---|---|---|
| — | [INDEX](index.ru.html) | Оглавление · как читать чертёж | — |
| DL-01 | [FNN · Полносвязная нейросеть](01_fnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-02 | [CNN · Сверточная нейросеть](02_cnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-03 | [RNN · Рекуррентная нейросеть](03_rnn.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-04 | [LSTM · Долгая краткосрочная память](04_lstm.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-05 | [GRU · Управляемый рекуррентный блок](05_gru.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-06 | [Автоэнкодер](06_autoencoder.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-07 | [DBN · Глубокая сеть доверия](07_dbn.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-08 | [GAN · Порождающая состязательная сеть](08_gan.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-09 | [Трансформер](09_transformer.ru.html) | Базовые структуры | Ассистент Хару |
| DL-10 | [Проверка сводного чертежа](10_review.ru.html) | Проверка | Дрозофила · АбаБот |
| Последний лист | [Практикум · Приёмная заявок на проектирование](practice/index.ru.html) | Практика | Оценка · доктор |

Порядок листа: 3 строки → действующие лица → общая схема (сетка SVG) → спецификация деталей → почему такая конструкция | Формулы — коллега задаёт вопросы (ручной расчёт) → повседневность и производство → испытательный стенд → угол суждений ИИ → ограничения → викторина → заметки проверки → указатель знаний и онтология.

## Итоги проверки

По справочному материалу («9 Deep Learning Algorithms Every Engineer Should Know», 10 слайдов, автор не указан) учтены **7 исправлений и 4 дополнения**. Все рисунки нарисованы заново. Подробнее: [10 отчёт проверки](10_review.ru.html#errata).

## Папка

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Пересборка: `python3 build/build.py` (только часть: `python3 build/build.py 03 04`)

## Авторы

Текст · Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Персонажи и иллюстрации нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Phòng nghiên cứu bản vẽ học sâu 01 (DL BLUEPRINT)

Loạt bài giải thích phòng nghiên cứu, trong đó trợ lý **Haru**, thực tập sinh **Moa** và **Sia** tự vẽ chín mô hình học sâu tiêu biểu thành "bản vẽ thiết kế" từng tờ, và **Nhà nghiên cứu Ruồi giấm** cùng **AbaBot** thẩm định chín tờ đó gộp thành một tờ. Định dạng theo [Bùa chú prompt LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (đầu terminal · phông pixel · nền trắng).

- Trang: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html
- Đối tượng: nhân viên văn phòng và sinh viên mới tiếp cận AI (đọc được mà không cần biết code hay công thức)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc ở banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Danh mục bản vẽ

| Số | Bản vẽ | Họ | Soạn |
|---|---|---|---|
| — | [INDEX](index.vi.html) | Mục lục · Cách đọc bản vẽ | — |
| DL-01 | [FNN · Mạng nơ-ron truyền thẳng](01_fnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-02 | [CNN · Mạng nơ-ron tích chập](02_cnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-03 | [RNN · Mạng nơ-ron hồi quy](03_rnn.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-04 | [LSTM · Ghi nhớ dài-ngắn](04_lstm.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-05 | [GRU · Đơn vị hồi quy có cổng](05_gru.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-06 | [Autoencoder](06_autoencoder.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-07 | [DBN · Mạng niềm tin sâu](07_dbn.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-08 | [GAN · Mạng đối nghịch sinh](08_gan.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-09 | [Transformer](09_transformer.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-10 | [Thẩm định bản vẽ tổng hợp](10_review.vi.html) | Thẩm định | Nhà nghiên cứu Ruồi giấm · AbaBot |
| Trang cuối | [Phòng luyện tập · Tiếp nhận yêu cầu thiết kế](practice/index.vi.html) | Luyện tập | Phán quyết · Tiến sĩ |

Thứ tự một bản vẽ: tóm tắt 3 dòng → nhân vật → sơ đồ tổng thể (SVG lưới) → bảng linh kiện → vì sao thiết kế này | công thức do đồng nghiệp hỏi (tính tay) → đời sống·hiện trường → bàn thí nghiệm → góc phán đoán AI → hạn chế → câu đố kiểm tra → ghi chú thẩm định → chỉ mục tri thức·gói ontology.

## Tóm tắt thẩm định

Đã phản ánh **7 chỗ sửa · 4 chỗ bổ sung** từ tài liệu tham khảo (infographic 10 trang "9 Deep Learning Algorithms Every Engineer Should Know", không ghi tác giả). Tất cả hình đều vẽ mới. Chi tiết xem [10 Ý kiến thẩm định](10_review.vi.html#errata).

## Thư mục

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Dựng lại: `python3 build/build.py` (chỉ một phần: `python3 build/build.py 03 04`)

## Người làm

Tác giả · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc M-Robo

Thiết lập nhân vật và hình vẽ không được sử dụng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Лаборатория чертежей глубокого обучения 01 (DL BLUEPRINT)

Серия лабораторных разборов, где ассистент **Хару**, стажёрки **Моа** и **Сия** по одному рисуют «чертежи» девяти основных моделей глубокого обучения, а **Дрозофила** и **АбаБот** проверяют все листы вместе. Оформление следует [Магическим заклинаниям LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (шапка терминала · пиксельный шрифт · белый фон).

- Сайт: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html
- Читатели: начинающие офисные работники и студенты (читается без кода и формул)

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 справа внизу. Выбор запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на перевод этого языка. Если вы зашли по адресу перевода, он открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` и т.п.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Список чертежей

| Номер | Чертёж | Серия | Автор |
|---|---|---|---|
| — | [INDEX](index.ru.html) | Оглавление · как читать чертёж | — |
| DL-01 | [FNN · Полносвязная нейросеть](01_fnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-02 | [CNN · Сверточная нейросеть](02_cnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-03 | [RNN · Рекуррентная нейросеть](03_rnn.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-04 | [LSTM · Долгая краткосрочная память](04_lstm.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-05 | [GRU · Управляемый рекуррентный блок](05_gru.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-06 | [Автоэнкодер](06_autoencoder.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-07 | [DBN · Глубокая сеть доверия](07_dbn.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-08 | [GAN · Порождающая состязательная сеть](08_gan.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-09 | [Трансформер](09_transformer.ru.html) | Базовые структуры | Ассистент Хару |
| DL-10 | [Проверка сводного чертежа](10_review.ru.html) | Проверка | Дрозофила · АбаБот |
| Последний лист | [Практикум · Приёмная заявок на проектирование](practice/index.ru.html) | Практика | Оценка · доктор |

Порядок листа: 3 строки → действующие лица → общая схема (сетка SVG) → спецификация деталей → почему такая конструкция | Формулы — коллега задаёт вопросы (ручной расчёт) → повседневность и производство → испытательный стенд → угол суждений ИИ → ограничения → викторина → заметки проверки → указатель знаний и онтология.

## Итоги проверки

По справочному материалу («9 Deep Learning Algorithms Every Engineer Should Know», 10 слайдов, автор не указан) учтены **7 исправлений и 4 дополнения**. Все рисунки нарисованы заново. Подробнее: [10 отчёт проверки](10_review.ru.html#errata).

## Папка

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Пересборка: `python3 build/build.py` (только часть: `python3 build/build.py 03 04`)

## Авторы

Текст · Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Персонажи и иллюстрации нельзя использовать без разрешения правообладателя.

---

<a id="en"></a>

# Deep Learning Blueprint Lab 01 (DL BLUEPRINT)

A lab commentary series in which assistant **Haru**, interns **Moa** and **Sia** each draw nine representative deep learning models as "blueprints", one sheet each, and the **Fruit Fly Researcher** and **AbaBot** review the nine sheets together on one page. The format follows the [LLM Magic Spellbook](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal header · pixel font · white background).

- Site: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html
- Readers: office workers and students new to AI (readable without code or math)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto switch: on first visiting a Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address keeps you there.
- Append `?lang=en` (or the matching code) to the address to open that language directly.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Drawing list

| No. | Sheet | Series | Drawn by |
|---|---|---|---|
| — | [INDEX](index.en.html) | Contents · how to read a sheet | — |
| DL-01 | [FNN · Feedforward neural network](01_fnn.en.html) | Basic structure | Assistant Haru |
| DL-02 | [CNN · Convolutional neural network](02_cnn.en.html) | Basic structure | Assistant Haru |
| DL-03 | [RNN · Recurrent neural network](03_rnn.en.html) | Sequence & memory | Intern Moa |
| DL-04 | [LSTM · Long short-term memory](04_lstm.en.html) | Sequence & memory | Intern Moa |
| DL-05 | [GRU · Gated recurrent unit](05_gru.en.html) | Sequence & memory | Intern Moa |
| DL-06 | [Autoencoder](06_autoencoder.en.html) | Compression & generation | Intern Sia |
| DL-07 | [DBN · Deep belief network](07_dbn.en.html) | Compression & generation | Intern Sia |
| DL-08 | [GAN · Generative adversarial network](08_gan.en.html) | Compression & generation | Intern Sia |
| DL-09 | [Transformer](09_transformer.en.html) | Basic structure | Assistant Haru |
| DL-10 | [Overall blueprint review](10_review.en.html) | Reviewed by | Fruit Fly Researcher · AbaBot |
| Last sheet | [Practice bench · Design request desk](practice/index.en.html) | Practice | Verdict · Doctor |

Order within one sheet: three-line summary → characters → overall structure (grid SVG) → parts list → why this design | a colleague asks the formulas (hand calculation) → everyday & field use → test bench → AI judgment corner → limits → check quiz → review notes → index & ontology bundle.

## Review summary

We applied **7 corrections and 4 additions** from the reference materials (the "9 Deep Learning Algorithms Every Engineer Should Know" infographic, 10 sheets, author not stated). All drawings were newly drawn. Details in [10 Review notes](10_review.en.html#errata).

## Folder

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Rebuild: `python3 build/build.py` (only some: `python3 build/build.py 03 04`)

## Made by

Text · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

Character settings and illustrations may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 深度学习设计图纸实验室 01 (DL BLUEPRINT)

助手 **Haru**、实习生 **Moa**·**Sia** 将九种代表性深度学习模型各绘制成一张"设计图纸"并交付，**果蝇研究员**与**算盘宝**将九张图纸汇总审校的实验室讲解系列。版式遵循 [LLM 魔法咒语书](https://adminmrobo.github.io/Automate_prompt_lab/)（终端标题栏 · 像素字体 · 白色背景）。

- 网站：https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html
- 读者：初次接触 AI 的上班族与学生（不懂代码与公式也能读懂）

## 语言

本系列提供韩语原版及六种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版本。若直接打开翻译版网址，则原样打开。
- 在网址末尾加上如 `?lang=en` 即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 图纸目录

| 编号 | 图纸 | 系列 | 绘制 |
|---|---|---|---|
| — | [INDEX](index.zh.html) | 目录 · 图纸阅读方法 | — |
| DL-01 | [FNN · 前馈神经网络](01_fnn.zh.html) | 基本结构 | 助手 Haru |
| DL-02 | [CNN · 卷积神经网络](02_cnn.zh.html) | 基本结构 | 助手 Haru |
| DL-03 | [RNN · 循环神经网络](03_rnn.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-04 | [LSTM · 长短期记忆](04_lstm.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-05 | [GRU · 门控循环单元](05_gru.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-06 | [自编码器](06_autoencoder.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-07 | [DBN · 深度信念网络](07_dbn.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-08 | [GAN · 生成对抗网络](08_gan.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-09 | [Transformer](09_transformer.zh.html) | 基本结构 | 助手 Haru |
| DL-10 | [总览图纸审校](10_review.zh.html) | 审校 | 果蝇研究员 · 算盘宝 |
| 最后一张 | [实战练习室 · 设计委托受理处](practice/index.zh.html) | 练习 | 判定 · 博士 |

一张图纸的顺序：三行摘要 → 登场人物 → 整体结构图（方格 SVG）→ 零件清单 → 为什么这样设计 | 公式交给同事提问（手算）→ 日常·现场 → 实验台 → AI 判断角 → 局限 → 确认测验 → 审校笔记 → 知识索引·本体论包。

## 审校结果摘要

已反映参考资料（「9 Deep Learning Algorithms Every Engineer Should Know」信息图 10 张，未标注作者）中的**修改 7 处 · 补充 4 处**。图画均为重新绘制。详情见 [10 审校意见书](10_review.zh.html#errata)。

## 文件夹

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

重新构建：`python3 build/build.py`（仅部分：`python3 build/build.py 03 04`）

## 制作者

撰文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

角色设定与插图未经版权所有者许可不得使用。

---

<a id="ja"></a>

# ディープラーニング設計図面研究室 01 (DL BLUEPRINT)

助手 **ハル**、インターン **モア**・**シア** が代表的なディープラーニングモデル9種を一枚ずつ「設計図面」として直接描いて届け、**ショウジョウバエ研究員** と **アバボット** が十枚を一枚にまとめて監修する研究室の解説シリーズです。形式は [LLMの魔法の呪文書](https://adminmrobo.github.io/Automate_prompt_lab/)（ターミナルの頭・ピクセルフォント・白背景）に従います。

- サイト: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html
- 読者: AIを初めて知る会社員・学生（コードや数式を知らなくても読めるように）

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 開く |
|---|---|---|
| 한국어 | `index.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 図面目録

| 番号 | 図面 | 系列 | 作成 |
|---|---|---|---|
| — | [INDEX](index.ja.html) | 目次 · 図面の読み方 | — |
| DL-01 | [FNN · フィードフォワード・ニューラルネットワーク](01_fnn.ja.html) | 基本構造 | 助手ハル |
| DL-02 | [CNN · 畳み込みニューラルネットワーク](02_cnn.ja.html) | 基本構造 | 助手ハル |
| DL-03 | [RNN · 再帰型ニューラルネットワーク](03_rnn.ja.html) | 順序・記憶 | インターンのモア |
| DL-04 | [LSTM · 長短期記憶](04_lstm.ja.html) | 順序・記憶 | インターンのモア |
| DL-05 | [GRU · ゲート付き再帰ユニット](05_gru.ja.html) | 順序・記憶 | インターンのモア |
| DL-06 | [オートエンコーダ](06_autoencoder.ja.html) | 圧縮・生成 | インターンのシア |
| DL-07 | [DBN · 深層信念ネットワーク](07_dbn.ja.html) | 圧縮・生成 | インターンのシア |
| DL-08 | [GAN · 敵対的生成ネットワーク](08_gan.ja.html) | 圧縮・生成 | インターンのシア |
| DL-09 | [トランスフォーマー](09_transformer.ja.html) | 基本構造 | 助手ハル |
| DL-10 | [総括図面の監修](10_review.ja.html) | 監修 | ショウジョウバエ研究員・アバボット |
| 最後の一枚 | [実践演習室 · 設計依頼受付](practice/index.ja.html) | 演習 | 判定 · 博士 |

図面一枚の順序: 3行要約 → 登場人物 → 全体構造図（方眼SVG） → 部品明細 → なぜこの設計 | 数式は仲間が代わりに質問（手計算） → 日常・現場 → 実験台 → AI判断コーナー → 限界 → 確認クイズ → 監修メモ → 索引・オントロジーの束。

## 監修結果の要約

参考資料（「9 Deep Learning Algorithms Every Engineer Should Know」インフォグラフィック10枚、作成者表記なし）から、**直し7件・補足4件**を反映しました。図はすべて新たに描いています。詳しくは [10 監修意見書](10_review.ja.html#errata)。

## フォルダ

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

組み直し: `python3 build/build.py`（一部だけ: `python3 build/build.py 03 04`）

## 作った人

文 · アン・サンソン (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

キャラクター設定・絵は著作権者の許可なく使用できません。

---

<a id="uz"></a>

# Chuqur o‘rganish chizmalari laboratoriyasi 01 (DL BLUEPRINT)

Yordamchi **Haru**, stajyorlar **Moa**·**Sia** asosiy chuqur o‘rganish modellarining 9 turini bir-bir «chizma» qilib topshiradi, **Drosophila tadqiqotchisi** va **AbaBot** esa to‘qqiz varaqni bitta varaqqa jamlab nazorat qiladi. [LLM sehrli buyruqnomasi](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal bosh qismi · piksel shrift · oq fon) uslubiga amal qilinadi.

- Sayt: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html
- Auditoriya: AI ga yangi kirgan xodimlar va talabalar (kod va formulalarni bilmasdan o‘qishi uchun)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxa bilan o‘qiladi.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Chizmalar ro'yxati

| Raqam | Chizma | Oila | Tuzuvchi |
|---|---|---|---|
| — | [INDEX](index.uz.html) | Mundarija · chizmani o‘qish usuli | — |
| DL-01 | [FNN · Feedforward neyron tarmoq](01_fnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-02 | [CNN · Konvolyutsion neyron tarmoq](02_cnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-03 | [RNN · Rekurrent neyron tarmoq](03_rnn.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-04 | [LSTM · Uzoq-qisqa muddatli xotira](04_lstm.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-05 | [GRU · Gate recurrent unit](05_gru.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-06 | [Avtoenkoder](06_autoencoder.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-07 | [DBN · Chuqur ishonch tarmog‘i](07_dbn.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-08 | [GAN · Raqobatlashuvchi generativ tarmoq](08_gan.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-09 | [Transformer](09_transformer.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-10 | [Umumiy chizma nazorati](10_review.uz.html) | Tekshiruv | Meva pashshasi tadqiqotchisi · AbaBot |
| Oxirgi varaq | [Amaliyot xonasi · Loyiha buyurtma qabulxonasi](practice/index.uz.html) | Mashq | Hukm · Doktor |

Bir chizma tartibi: 3 qatorli xulosa → qatnashuvchilar → umumiy tuzilma (katakli SVG) → qismlar ro‘yxati → nega aynan shunday | formulalarni hamkasb so‘raydi (qo‘lda hisob) → kundalik·dala → tajriba stoli → AI hukm burchagi → cheklovlar → tekshiruv testi → nazorat eslatmalari → atamalar indeksi·ontologiya to‘plami.

## Nazorat natijasi xulosasi

Manba ("9 Deep Learning Algorithms Every Engineer Should Know" infografikasi, 10 varaq, muallif ko‘rsatilmagan) bo‘yicha **7 ta tuzatish · 4 ta qo‘shimcha** kiritildi. Rasmlar hammasi qayta chizildi. Batafsil: [10 nazorat xulosasi](10_review.uz.html#errata).

## Papka

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Qayta yig‘ish: `python3 build/build.py` (faqat ba’zilari: `python3 build/build.py 03 04`)

## Muallif

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Qahramon sozlamalari va rasmlar mualliflik huquqi egasining ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория чертежей глубокого обучения 01 (DL BLUEPRINT)

Серия лабораторных разборов, где ассистент **Хару**, стажёрки **Моа** и **Сия** по одному рисуют «чертежи» девяти основных моделей глубокого обучения, а **Дрозофила** и **АбаБот** проверяют все листы вместе. Оформление следует [Магическим заклинаниям LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (шапка терминала · пиксельный шрифт · белый фон).

- Сайт: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html
- Читатели: начинающие офисные работники и студенты (читается без кода и формул)

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 справа внизу. Выбор запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на перевод этого языка. Если вы зашли по адресу перевода, он открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` и т.п.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Список чертежей

| Номер | Чертёж | Серия | Автор |
|---|---|---|---|
| — | [INDEX](index.ru.html) | Оглавление · как читать чертёж | — |
| DL-01 | [FNN · Полносвязная нейросеть](01_fnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-02 | [CNN · Сверточная нейросеть](02_cnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-03 | [RNN · Рекуррентная нейросеть](03_rnn.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-04 | [LSTM · Долгая краткосрочная память](04_lstm.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-05 | [GRU · Управляемый рекуррентный блок](05_gru.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-06 | [Автоэнкодер](06_autoencoder.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-07 | [DBN · Глубокая сеть доверия](07_dbn.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-08 | [GAN · Порождающая состязательная сеть](08_gan.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-09 | [Трансформер](09_transformer.ru.html) | Базовые структуры | Ассистент Хару |
| DL-10 | [Проверка сводного чертежа](10_review.ru.html) | Проверка | Дрозофила · АбаБот |
| Последний лист | [Практикум · Приёмная заявок на проектирование](practice/index.ru.html) | Практика | Оценка · доктор |

Порядок листа: 3 строки → действующие лица → общая схема (сетка SVG) → спецификация деталей → почему такая конструкция | Формулы — коллега задаёт вопросы (ручной расчёт) → повседневность и производство → испытательный стенд → угол суждений ИИ → ограничения → викторина → заметки проверки → указатель знаний и онтология.

## Итоги проверки

По справочному материалу («9 Deep Learning Algorithms Every Engineer Should Know», 10 слайдов, автор не указан) учтены **7 исправлений и 4 дополнения**. Все рисунки нарисованы заново. Подробнее: [10 отчёт проверки](10_review.ru.html#errata).

## Папка

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Пересборка: `python3 build/build.py` (только часть: `python3 build/build.py 03 04`)

## Авторы

Текст · Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Персонажи и иллюстрации нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Phòng nghiên cứu bản vẽ học sâu 01 (DL BLUEPRINT)

Loạt bài giải thích phòng nghiên cứu, trong đó trợ lý **Haru**, thực tập sinh **Moa** và **Sia** tự vẽ chín mô hình học sâu tiêu biểu thành "bản vẽ thiết kế" từng tờ, và **Nhà nghiên cứu Ruồi giấm** cùng **AbaBot** thẩm định chín tờ đó gộp thành một tờ. Định dạng theo [Bùa chú prompt LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (đầu terminal · phông pixel · nền trắng).

- Trang: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html
- Đối tượng: nhân viên văn phòng và sinh viên mới tiếp cận AI (đọc được mà không cần biết code hay công thức)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc ở banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Danh mục bản vẽ

| Số | Bản vẽ | Họ | Soạn |
|---|---|---|---|
| — | [INDEX](index.vi.html) | Mục lục · Cách đọc bản vẽ | — |
| DL-01 | [FNN · Mạng nơ-ron truyền thẳng](01_fnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-02 | [CNN · Mạng nơ-ron tích chập](02_cnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-03 | [RNN · Mạng nơ-ron hồi quy](03_rnn.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-04 | [LSTM · Ghi nhớ dài-ngắn](04_lstm.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-05 | [GRU · Đơn vị hồi quy có cổng](05_gru.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-06 | [Autoencoder](06_autoencoder.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-07 | [DBN · Mạng niềm tin sâu](07_dbn.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-08 | [GAN · Mạng đối nghịch sinh](08_gan.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-09 | [Transformer](09_transformer.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-10 | [Thẩm định bản vẽ tổng hợp](10_review.vi.html) | Thẩm định | Nhà nghiên cứu Ruồi giấm · AbaBot |
| Trang cuối | [Phòng luyện tập · Tiếp nhận yêu cầu thiết kế](practice/index.vi.html) | Luyện tập | Phán quyết · Tiến sĩ |

Thứ tự một bản vẽ: tóm tắt 3 dòng → nhân vật → sơ đồ tổng thể (SVG lưới) → bảng linh kiện → vì sao thiết kế này | công thức do đồng nghiệp hỏi (tính tay) → đời sống·hiện trường → bàn thí nghiệm → góc phán đoán AI → hạn chế → câu đố kiểm tra → ghi chú thẩm định → chỉ mục tri thức·gói ontology.

## Tóm tắt thẩm định

Đã phản ánh **7 chỗ sửa · 4 chỗ bổ sung** từ tài liệu tham khảo (infographic 10 trang "9 Deep Learning Algorithms Every Engineer Should Know", không ghi tác giả). Tất cả hình đều vẽ mới. Chi tiết xem [10 Ý kiến thẩm định](10_review.vi.html#errata).

## Thư mục

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Dựng lại: `python3 build/build.py` (chỉ một phần: `python3 build/build.py 03 04`)

## Người làm

Tác giả · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc M-Robo

Thiết lập nhân vật và hình vẽ không được sử dụng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Phòng nghiên cứu bản vẽ học sâu 01 (DL BLUEPRINT)

Loạt bài giải thích phòng nghiên cứu, trong đó trợ lý **Haru**, thực tập sinh **Moa** và **Sia** tự vẽ chín mô hình học sâu tiêu biểu thành "bản vẽ thiết kế" từng tờ, và **Nhà nghiên cứu Ruồi giấm** cùng **AbaBot** thẩm định chín tờ đó gộp thành một tờ. Định dạng theo [Bùa chú prompt LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (đầu terminal · phông pixel · nền trắng).

- Trang: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html
- Đối tượng: nhân viên văn phòng và sinh viên mới tiếp cận AI (đọc được mà không cần biết code hay công thức)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc ở banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Danh mục bản vẽ

| Số | Bản vẽ | Họ | Soạn |
|---|---|---|---|
| — | [INDEX](index.vi.html) | Mục lục · Cách đọc bản vẽ | — |
| DL-01 | [FNN · Mạng nơ-ron truyền thẳng](01_fnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-02 | [CNN · Mạng nơ-ron tích chập](02_cnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-03 | [RNN · Mạng nơ-ron hồi quy](03_rnn.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-04 | [LSTM · Ghi nhớ dài-ngắn](04_lstm.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-05 | [GRU · Đơn vị hồi quy có cổng](05_gru.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-06 | [Autoencoder](06_autoencoder.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-07 | [DBN · Mạng niềm tin sâu](07_dbn.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-08 | [GAN · Mạng đối nghịch sinh](08_gan.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-09 | [Transformer](09_transformer.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-10 | [Thẩm định bản vẽ tổng hợp](10_review.vi.html) | Thẩm định | Nhà nghiên cứu Ruồi giấm · AbaBot |
| Trang cuối | [Phòng luyện tập · Tiếp nhận yêu cầu thiết kế](practice/index.vi.html) | Luyện tập | Phán quyết · Tiến sĩ |

Thứ tự một bản vẽ: tóm tắt 3 dòng → nhân vật → sơ đồ tổng thể (SVG lưới) → bảng linh kiện → vì sao thiết kế này | công thức do đồng nghiệp hỏi (tính tay) → đời sống·hiện trường → bàn thí nghiệm → góc phán đoán AI → hạn chế → câu đố kiểm tra → ghi chú thẩm định → chỉ mục tri thức·gói ontology.

## Tóm tắt thẩm định

Đã phản ánh **7 chỗ sửa · 4 chỗ bổ sung** từ tài liệu tham khảo (infographic 10 trang "9 Deep Learning Algorithms Every Engineer Should Know", không ghi tác giả). Tất cả hình đều vẽ mới. Chi tiết xem [10 Ý kiến thẩm định](10_review.vi.html#errata).

## Thư mục

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Dựng lại: `python3 build/build.py` (chỉ một phần: `python3 build/build.py 03 04`)

## Người làm

Tác giả · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc M-Robo

Thiết lập nhân vật và hình vẽ không được sử dụng khi chưa có sự cho phép của chủ bản quyền.

---

<a id="en"></a>

# Deep Learning Blueprint Lab 01 (DL BLUEPRINT)

A lab commentary series in which assistant **Haru**, interns **Moa** and **Sia** each draw nine representative deep learning models as "blueprints", one sheet each, and the **Fruit Fly Researcher** and **AbaBot** review the nine sheets together on one page. The format follows the [LLM Magic Spellbook](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal header · pixel font · white background).

- Site: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html
- Readers: office workers and students new to AI (readable without code or math)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto switch: on first visiting a Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address keeps you there.
- Append `?lang=en` (or the matching code) to the address to open that language directly.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Drawing list

| No. | Sheet | Series | Drawn by |
|---|---|---|---|
| — | [INDEX](index.en.html) | Contents · how to read a sheet | — |
| DL-01 | [FNN · Feedforward neural network](01_fnn.en.html) | Basic structure | Assistant Haru |
| DL-02 | [CNN · Convolutional neural network](02_cnn.en.html) | Basic structure | Assistant Haru |
| DL-03 | [RNN · Recurrent neural network](03_rnn.en.html) | Sequence & memory | Intern Moa |
| DL-04 | [LSTM · Long short-term memory](04_lstm.en.html) | Sequence & memory | Intern Moa |
| DL-05 | [GRU · Gated recurrent unit](05_gru.en.html) | Sequence & memory | Intern Moa |
| DL-06 | [Autoencoder](06_autoencoder.en.html) | Compression & generation | Intern Sia |
| DL-07 | [DBN · Deep belief network](07_dbn.en.html) | Compression & generation | Intern Sia |
| DL-08 | [GAN · Generative adversarial network](08_gan.en.html) | Compression & generation | Intern Sia |
| DL-09 | [Transformer](09_transformer.en.html) | Basic structure | Assistant Haru |
| DL-10 | [Overall blueprint review](10_review.en.html) | Reviewed by | Fruit Fly Researcher · AbaBot |
| Last sheet | [Practice bench · Design request desk](practice/index.en.html) | Practice | Verdict · Doctor |

Order within one sheet: three-line summary → characters → overall structure (grid SVG) → parts list → why this design | a colleague asks the formulas (hand calculation) → everyday & field use → test bench → AI judgment corner → limits → check quiz → review notes → index & ontology bundle.

## Review summary

We applied **7 corrections and 4 additions** from the reference materials (the "9 Deep Learning Algorithms Every Engineer Should Know" infographic, 10 sheets, author not stated). All drawings were newly drawn. Details in [10 Review notes](10_review.en.html#errata).

## Folder

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Rebuild: `python3 build/build.py` (only some: `python3 build/build.py 03 04`)

## Made by

Text · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

Character settings and illustrations may not be used without permission from the copyright holder.

---

<a id="zh"></a>

# 深度学习设计图纸实验室 01 (DL BLUEPRINT)

助手 **Haru**、实习生 **Moa**·**Sia** 将九种代表性深度学习模型各绘制成一张"设计图纸"并交付，**果蝇研究员**与**算盘宝**将九张图纸汇总审校的实验室讲解系列。版式遵循 [LLM 魔法咒语书](https://adminmrobo.github.io/Automate_prompt_lab/)（终端标题栏 · 像素字体 · 白色背景）。

- 网站：https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html
- 读者：初次接触 AI 的上班族与学生（不懂代码与公式也能读懂）

## 语言

本系列提供韩语原版及六种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版本。若直接打开翻译版网址，则原样打开。
- 在网址末尾加上如 `?lang=en` 即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 图纸目录

| 编号 | 图纸 | 系列 | 绘制 |
|---|---|---|---|
| — | [INDEX](index.zh.html) | 目录 · 图纸阅读方法 | — |
| DL-01 | [FNN · 前馈神经网络](01_fnn.zh.html) | 基本结构 | 助手 Haru |
| DL-02 | [CNN · 卷积神经网络](02_cnn.zh.html) | 基本结构 | 助手 Haru |
| DL-03 | [RNN · 循环神经网络](03_rnn.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-04 | [LSTM · 长短期记忆](04_lstm.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-05 | [GRU · 门控循环单元](05_gru.zh.html) | 序列·记忆 | 实习生 Moa |
| DL-06 | [自编码器](06_autoencoder.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-07 | [DBN · 深度信念网络](07_dbn.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-08 | [GAN · 生成对抗网络](08_gan.zh.html) | 压缩·生成 | 实习生西娅 |
| DL-09 | [Transformer](09_transformer.zh.html) | 基本结构 | 助手 Haru |
| DL-10 | [总览图纸审校](10_review.zh.html) | 审校 | 果蝇研究员 · 算盘宝 |
| 最后一张 | [实战练习室 · 设计委托受理处](practice/index.zh.html) | 练习 | 判定 · 博士 |

一张图纸的顺序：三行摘要 → 登场人物 → 整体结构图（方格 SVG）→ 零件清单 → 为什么这样设计 | 公式交给同事提问（手算）→ 日常·现场 → 实验台 → AI 判断角 → 局限 → 确认测验 → 审校笔记 → 知识索引·本体论包。

## 审校结果摘要

已反映参考资料（「9 Deep Learning Algorithms Every Engineer Should Know」信息图 10 张，未标注作者）中的**修改 7 处 · 补充 4 处**。图画均为重新绘制。详情见 [10 审校意见书](10_review.zh.html#errata)。

## 文件夹

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

重新构建：`python3 build/build.py`（仅部分：`python3 build/build.py 03 04`）

## 制作者

撰文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

角色设定与插图未经版权所有者许可不得使用。

---

<a id="ja"></a>

# ディープラーニング設計図面研究室 01 (DL BLUEPRINT)

助手 **ハル**、インターン **モア**・**シア** が代表的なディープラーニングモデル9種を一枚ずつ「設計図面」として直接描いて届け、**ショウジョウバエ研究員** と **アバボット** が十枚を一枚にまとめて監修する研究室の解説シリーズです。形式は [LLMの魔法の呪文書](https://adminmrobo.github.io/Automate_prompt_lab/)（ターミナルの頭・ピクセルフォント・白背景）に従います。

- サイト: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html
- 読者: AIを初めて知る会社員・学生（コードや数式を知らなくても読めるように）

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語なら、その言語版へ移ります。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 開く |
|---|---|---|
| 한국어 | `index.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [開く](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 図面目録

| 番号 | 図面 | 系列 | 作成 |
|---|---|---|---|
| — | [INDEX](index.ja.html) | 目次 · 図面の読み方 | — |
| DL-01 | [FNN · フィードフォワード・ニューラルネットワーク](01_fnn.ja.html) | 基本構造 | 助手ハル |
| DL-02 | [CNN · 畳み込みニューラルネットワーク](02_cnn.ja.html) | 基本構造 | 助手ハル |
| DL-03 | [RNN · 再帰型ニューラルネットワーク](03_rnn.ja.html) | 順序・記憶 | インターンのモア |
| DL-04 | [LSTM · 長短期記憶](04_lstm.ja.html) | 順序・記憶 | インターンのモア |
| DL-05 | [GRU · ゲート付き再帰ユニット](05_gru.ja.html) | 順序・記憶 | インターンのモア |
| DL-06 | [オートエンコーダ](06_autoencoder.ja.html) | 圧縮・生成 | インターンのシア |
| DL-07 | [DBN · 深層信念ネットワーク](07_dbn.ja.html) | 圧縮・生成 | インターンのシア |
| DL-08 | [GAN · 敵対的生成ネットワーク](08_gan.ja.html) | 圧縮・生成 | インターンのシア |
| DL-09 | [トランスフォーマー](09_transformer.ja.html) | 基本構造 | 助手ハル |
| DL-10 | [総括図面の監修](10_review.ja.html) | 監修 | ショウジョウバエ研究員・アバボット |
| 最後の一枚 | [実践演習室 · 設計依頼受付](practice/index.ja.html) | 演習 | 判定 · 博士 |

図面一枚の順序: 3行要約 → 登場人物 → 全体構造図（方眼SVG） → 部品明細 → なぜこの設計 | 数式は仲間が代わりに質問（手計算） → 日常・現場 → 実験台 → AI判断コーナー → 限界 → 確認クイズ → 監修メモ → 索引・オントロジーの束。

## 監修結果の要約

参考資料（「9 Deep Learning Algorithms Every Engineer Should Know」インフォグラフィック10枚、作成者表記なし）から、**直し7件・補足4件**を反映しました。図はすべて新たに描いています。詳しくは [10 監修意見書](10_review.ja.html#errata)。

## フォルダ

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

組み直し: `python3 build/build.py`（一部だけ: `python3 build/build.py 03 04`）

## 作った人

文 · アン・サンソン (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

キャラクター設定・絵は著作権者の許可なく使用できません。

---

<a id="uz"></a>

# Chuqur o‘rganish chizmalari laboratoriyasi 01 (DL BLUEPRINT)

Yordamchi **Haru**, stajyorlar **Moa**·**Sia** asosiy chuqur o‘rganish modellarining 9 turini bir-bir «chizma» qilib topshiradi, **Drosophila tadqiqotchisi** va **AbaBot** esa to‘qqiz varaqni bitta varaqqa jamlab nazorat qiladi. [LLM sehrli buyruqnomasi](https://adminmrobo.github.io/Automate_prompt_lab/) (terminal bosh qismi · piksel shrift · oq fon) uslubiga amal qilinadi.

- Sayt: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html
- Auditoriya: AI ga yangi kirgan xodimlar va talabalar (kod va formulalarni bilmasdan o‘qishi uchun)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxa bilan o‘qiladi.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Chizmalar ro'yxati

| Raqam | Chizma | Oila | Tuzuvchi |
|---|---|---|---|
| — | [INDEX](index.uz.html) | Mundarija · chizmani o‘qish usuli | — |
| DL-01 | [FNN · Feedforward neyron tarmoq](01_fnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-02 | [CNN · Konvolyutsion neyron tarmoq](02_cnn.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-03 | [RNN · Rekurrent neyron tarmoq](03_rnn.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-04 | [LSTM · Uzoq-qisqa muddatli xotira](04_lstm.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-05 | [GRU · Gate recurrent unit](05_gru.uz.html) | Ketma-ketlik·xotira | Stajyor Moa |
| DL-06 | [Avtoenkoder](06_autoencoder.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-07 | [DBN · Chuqur ishonch tarmog‘i](07_dbn.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-08 | [GAN · Raqobatlashuvchi generativ tarmoq](08_gan.uz.html) | Siqish·generatsiya | Stajyor Sia |
| DL-09 | [Transformer](09_transformer.uz.html) | Asosiy tuzilma | Yordamchi Haru |
| DL-10 | [Umumiy chizma nazorati](10_review.uz.html) | Tekshiruv | Meva pashshasi tadqiqotchisi · AbaBot |
| Oxirgi varaq | [Amaliyot xonasi · Loyiha buyurtma qabulxonasi](practice/index.uz.html) | Mashq | Hukm · Doktor |

Bir chizma tartibi: 3 qatorli xulosa → qatnashuvchilar → umumiy tuzilma (katakli SVG) → qismlar ro‘yxati → nega aynan shunday | formulalarni hamkasb so‘raydi (qo‘lda hisob) → kundalik·dala → tajriba stoli → AI hukm burchagi → cheklovlar → tekshiruv testi → nazorat eslatmalari → atamalar indeksi·ontologiya to‘plami.

## Nazorat natijasi xulosasi

Manba ("9 Deep Learning Algorithms Every Engineer Should Know" infografikasi, 10 varaq, muallif ko‘rsatilmagan) bo‘yicha **7 ta tuzatish · 4 ta qo‘shimcha** kiritildi. Rasmlar hammasi qayta chizildi. Batafsil: [10 nazorat xulosasi](10_review.uz.html#errata).

## Papka

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Qayta yig‘ish: `python3 build/build.py` (faqat ba’zilari: `python3 build/build.py 03 04`)

## Muallif

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

Qahramon sozlamalari va rasmlar mualliflik huquqi egasining ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория чертежей глубокого обучения 01 (DL BLUEPRINT)

Серия лабораторных разборов, где ассистент **Хару**, стажёрки **Моа** и **Сия** по одному рисуют «чертежи» девяти основных моделей глубокого обучения, а **Дрозофила** и **АбаБот** проверяют все листы вместе. Оформление следует [Магическим заклинаниям LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (шапка терминала · пиксельный шрифт · белый фон).

- Сайт: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html
- Читатели: начинающие офисные работники и студенты (читается без кода и формул)

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 справа внизу. Выбор запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на перевод этого языка. Если вы зашли по адресу перевода, он открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` и т.п.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Список чертежей

| Номер | Чертёж | Серия | Автор |
|---|---|---|---|
| — | [INDEX](index.ru.html) | Оглавление · как читать чертёж | — |
| DL-01 | [FNN · Полносвязная нейросеть](01_fnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-02 | [CNN · Сверточная нейросеть](02_cnn.ru.html) | Базовые структуры | Ассистент Хару |
| DL-03 | [RNN · Рекуррентная нейросеть](03_rnn.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-04 | [LSTM · Долгая краткосрочная память](04_lstm.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-05 | [GRU · Управляемый рекуррентный блок](05_gru.ru.html) | Последовательность и память | Стажёрка Моа |
| DL-06 | [Автоэнкодер](06_autoencoder.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-07 | [DBN · Глубокая сеть доверия](07_dbn.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-08 | [GAN · Порождающая состязательная сеть](08_gan.ru.html) | Сжатие и генерация | Стажёрка Сия |
| DL-09 | [Трансформер](09_transformer.ru.html) | Базовые структуры | Ассистент Хару |
| DL-10 | [Проверка сводного чертежа](10_review.ru.html) | Проверка | Дрозофила · АбаБот |
| Последний лист | [Практикум · Приёмная заявок на проектирование](practice/index.ru.html) | Практика | Оценка · доктор |

Порядок листа: 3 строки → действующие лица → общая схема (сетка SVG) → спецификация деталей → почему такая конструкция | Формулы — коллега задаёт вопросы (ручной расчёт) → повседневность и производство → испытательный стенд → угол суждений ИИ → ограничения → викторина → заметки проверки → указатель знаний и онтология.

## Итоги проверки

По справочному материалу («9 Deep Learning Algorithms Every Engineer Should Know», 10 слайдов, автор не указан) учтены **7 исправлений и 4 дополнения**. Все рисунки нарисованы заново. Подробнее: [10 отчёт проверки](10_review.ru.html#errata).

## Папка

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Пересборка: `python3 build/build.py` (только часть: `python3 build/build.py 03 04`)

## Авторы

Текст · Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

Персонажи и иллюстрации нельзя использовать без разрешения правообладателя.

---

<a id="vi"></a>

# Phòng nghiên cứu bản vẽ học sâu 01 (DL BLUEPRINT)

Loạt bài giải thích phòng nghiên cứu, trong đó trợ lý **Haru**, thực tập sinh **Moa** và **Sia** tự vẽ chín mô hình học sâu tiêu biểu thành "bản vẽ thiết kế" từng tờ, và **Nhà nghiên cứu Ruồi giấm** cùng **AbaBot** thẩm định chín tờ đó gộp thành một tờ. Định dạng theo [Bùa chú prompt LLM](https://adminmrobo.github.io/Automate_prompt_lab/) (đầu terminal · phông pixel · nền trắng).

- Trang: https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html
- Đối tượng: nhân viên văn phòng và sinh viên mới tiếp cận AI (đọc được mà không cần biết code hay công thức)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc ở banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_model_design_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Danh mục bản vẽ

| Số | Bản vẽ | Họ | Soạn |
|---|---|---|---|
| — | [INDEX](index.vi.html) | Mục lục · Cách đọc bản vẽ | — |
| DL-01 | [FNN · Mạng nơ-ron truyền thẳng](01_fnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-02 | [CNN · Mạng nơ-ron tích chập](02_cnn.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-03 | [RNN · Mạng nơ-ron hồi quy](03_rnn.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-04 | [LSTM · Ghi nhớ dài-ngắn](04_lstm.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-05 | [GRU · Đơn vị hồi quy có cổng](05_gru.vi.html) | Tuần tự·ghi nhớ | Thực tập sinh Moa |
| DL-06 | [Autoencoder](06_autoencoder.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-07 | [DBN · Mạng niềm tin sâu](07_dbn.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-08 | [GAN · Mạng đối nghịch sinh](08_gan.vi.html) | Nén·sinh | Thực tập sinh Sia |
| DL-09 | [Transformer](09_transformer.vi.html) | Cấu trúc cơ bản | Trợ lý Haru |
| DL-10 | [Thẩm định bản vẽ tổng hợp](10_review.vi.html) | Thẩm định | Nhà nghiên cứu Ruồi giấm · AbaBot |
| Trang cuối | [Phòng luyện tập · Tiếp nhận yêu cầu thiết kế](practice/index.vi.html) | Luyện tập | Phán quyết · Tiến sĩ |

Thứ tự một bản vẽ: tóm tắt 3 dòng → nhân vật → sơ đồ tổng thể (SVG lưới) → bảng linh kiện → vì sao thiết kế này | công thức do đồng nghiệp hỏi (tính tay) → đời sống·hiện trường → bàn thí nghiệm → góc phán đoán AI → hạn chế → câu đố kiểm tra → ghi chú thẩm định → chỉ mục tri thức·gói ontology.

## Tóm tắt thẩm định

Đã phản ánh **7 chỗ sửa · 4 chỗ bổ sung** từ tài liệu tham khảo (infographic 10 trang "9 Deep Learning Algorithms Every Engineer Should Know", không ghi tác giả). Tất cả hình đều vẽ mới. Chi tiết xem [10 Ý kiến thẩm định](10_review.vi.html#errata).

## Thư mục

```
index.html, 01_fnn.html … 10_review.html, practice/index.html   만든 페이지 (직접 고치지 말고 build/src를 고친 뒤 조립)
build/src/NN.html        도면 본문 원본
build/pages.py           페이지 머리 정보 · 지식 색인 원본 · 참고문헌
build/build.py           조립 (머리 틀 + 본문 + 지식 색인·꾸러미)
build/import_covers.py   받은 표지 반영 (python3 build/import_covers.py 받은폴더)
build/covers.py          대체 표지 만들기 (받은 표지가 있으면 건너뜀)
assets/css, assets/js    공용 스타일·동작 (외부 라이브러리 없음)
assets/img/chars         캐릭터 팩 픽셀아트 (fruitfly-lab-expressions)
assets/img/covers        표지 · 목차 썸네일 · 공유 미리보기
kg/                      지식 색인·꾸러미 모듈 (kgx.js, retrofit.py)
GENSPARK_covers.md       Genspark 표지 요청문 (대화 5개, 저장 이름 체크리스트) · build/genspark.py로 생성
cover_manifest.json      표지 현황판용 목록
```

Dựng lại: `python3 build/build.py` (chỉ một phần: `python3 build/build.py 03 04`)

## Người làm

Tác giả · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc M-Robo

Thiết lập nhân vật và hình vẽ không được sử dụng khi chưa có sự cho phép của chủ bản quyền.
