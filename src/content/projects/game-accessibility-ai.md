---
title: "Conversational AI Service for Game Accessibility"
titleKo: "게임 접근성 향상을 위한 RAG 기반 대화형 AI GAIA 개발 및 평가"
categories: [LLM/VLM, HCI, Accessibility]
summary: |
  <span style="display:block; text-align:justify; word-break:keep-all;">I developed and evaluated Game AI Assistant (GAIA), a RAG-based LLM chatbot that supports information seeking by players with disabilities to improve game accessibility. Through an accessibility panel session with players with disabilities, I identified their information needs and accessibility requirements during gameplay, then collected game and accessibility data to build a domain-specific database. Using Python, LangChain, and FAISS, I implemented a RAG pipeline that retrieves information relevant to user questions and incorporates the retrieved context into the LLM’s response generation. I also integrated voice input and output and game-screen image analysis into the Discord interface, extending GAIA into a conversational AI system that uses text, audio, and visual information during gameplay. In pilot testing, I quantitatively evaluated generated responses using ROUGE-1 and RDASS to assess content alignment and semantic similarity, and compared the results across metrics to analyze response characteristics.</span>
  <br>
  <span style="display:block; text-align:justify; word-break:keep-all;">게임 접근성 향상을 위해 장애 플레이어의 정보 탐색을 지원하는 RAG 기반 LLM 챗봇 Game AI Assistant(GAIA)를 개발하고 평가했습니다. 장애 플레이어 접근성 패널 세션을 통해 실제 플레이 과정에서 필요한 정보와 접근성 요구를 파악하고, 이를 바탕으로 게임 및 접근성 데이터를 직접 수집해 도메인 DB를 구축했습니다. 이후 Python, LangChain, FAISS를 활용해 사용자 질문과 관련된 정보를 검색하고, 검색 결과를 LLM의 답변 생성에 반영하는 RAG 파이프라인을 구현했습니다. 또한 실제 게임 플레이 중 사용할 수 있도록 Discord 인터페이스에 음성 입출력과 게임 화면 이미지 분석 기능을 연동해 텍스트, 음성, 시각 정보를 활용할 수 있는 대화형 AI 시스템으로 확장했습니다. 파일럿 테스트를 통해 생성 응답을 ROUGE-1과 RDASS로 정량 평가하여 응답의 내용 일치도와 의미적 유사성을 검증하고, 지표별 결과를 비교해 응답 특성을 분석했습니다.</span>
thumbnail: /images/gaia/discord-usage.png
date: 2025-02-01
periodEn: "2024.09 – 2025.02 (6 months)"
periodKo: "2024.09 – 2025.02 (6개월)"
section: "multimodal"
shortTitle: "GAIA (Game AI Assistant)"
shortTitleKo: "GAIA (게임 접근성 대화형 AI)"
roleEn: "Built the RAG-based chatbot in a team project"
roleKo: "팀 프로젝트에서 RAG 기반 챗봇 구현"
stack: ["Python", "GPT-4 Turbo", "LangChain", "FAISS", "Discord bot", "Google STT/TTS"]
resultEn: "HCIK 2025: GAIA development and evaluation on 19 questions; CHI 2025 LBW: related qualitative study of five players with disabilities"
resultKo: "HCIK 2025: GAIA 개발 및 질문 19개 평가; CHI 2025 LBW: 장애 플레이어 5명의 적응 과정에 관한 공동연구"
contribution: 40
---

## Project Overview

I developed and evaluated Game AI Assistant (GAIA), a RAG-based LLM chatbot that supports information seeking by players with disabilities to improve game accessibility. Through an accessibility panel session with players with disabilities, I identified their information needs and accessibility requirements during gameplay, then collected game and accessibility data to build a domain-specific database. Using Python, LangChain, and FAISS, I implemented a RAG pipeline that retrieves information relevant to user questions and incorporates the retrieved context into the LLM’s response generation. I also integrated voice input and output and game-screen image analysis into the Discord interface, extending GAIA into a conversational AI system that uses text, audio, and visual information during gameplay. In pilot testing, I quantitatively evaluated generated responses using ROUGE-1 and RDASS to assess content alignment and semantic similarity, and compared the results across metrics to analyze response characteristics.

<figure class="gaia-teaser" aria-label="GAIA usage and system architecture">
  <img src="/images/gaia/discord-usage.png" alt="GAIA Discord commands and interaction example" width="1600" height="531" />
  <img src="/images/gaia/system-architecture.svg" alt="GAIA architecture: STT input, GPT-4 Turbo, RAG retrieval, and TTS output" width="1400" height="460" />
</figure>

<!--
<div class="gaia-overview-images">
  <img src="/images/chi2025.jpg" alt="CHI 2025 research poster" loading="lazy" />
  <img src="/images/hcik.jpg" alt="HCI Korea 2025 research paper" loading="lazy" />
</div>
-->

## 프로젝트 개요

게임 접근성 향상을 위해 장애 플레이어의 정보 탐색을 지원하는 RAG 기반 LLM 챗봇 Game AI Assistant(GAIA)를 개발하고 평가했습니다. 장애 플레이어 접근성 패널 세션을 통해 실제 플레이 과정에서 필요한 정보와 접근성 요구를 파악하고, 이를 바탕으로 게임 및 접근성 데이터를 직접 수집해 도메인 DB를 구축했습니다. 이후 Python, LangChain, FAISS를 활용해 사용자 질문과 관련된 정보를 검색하고, 검색 결과를 LLM의 답변 생성에 반영하는 RAG 파이프라인을 구현했습니다. 또한 실제 게임 플레이 중 사용할 수 있도록 Discord 인터페이스에 음성 입출력과 게임 화면 이미지 분석 기능을 연동해 텍스트, 음성, 시각 정보를 활용할 수 있는 대화형 AI 시스템으로 확장했습니다. 파일럿 테스트를 통해 생성 응답을 ROUGE-1과 RDASS로 정량 평가하여 응답의 내용 일치도와 의미적 유사성을 검증하고, 지표별 결과를 비교해 응답 특성을 분석했습니다.

<figure class="gaia-teaser" aria-label="GAIA 사용 예시 및 시스템 구조">
  <img src="/images/gaia/discord-usage.png" alt="GAIA Discord 명령어와 사용 예시" width="1600" height="531" />
  <img src="/images/gaia/system-architecture.svg" alt="GAIA 시스템 구조: STT 입력, GPT-4 Turbo, RAG 검색 및 TTS 출력" width="1400" height="460" />
</figure>

<!--
<div class="gaia-overview-images">
  <img src="/images/chi2025.jpg" alt="CHI 2025 research poster" loading="lazy" />
  <img src="/images/hcik.jpg" alt="HCI Korea 2025 research paper" loading="lazy" />
</div>
-->

<!--
### Research Presentation Video

<p>
<div style="position:relative;padding-bottom:56.25%;height:0;">
<iframe
src="https://www.youtube.com/embed/pxwgWZB7xy4"
style="position:absolute;top:0;left:0;width:100%;height:100%;"
frameborder="0"
allowfullscreen>
</iframe>
</div>
</p>

-->

## 1) Research Background

Newcomers must learn controls, menus, terminology, and game rules before they can play comfortably. This study explored whether an LLM chatbot could provide question-specific guidance in a commercial game. Street Fighter 6 was selected because its complex controls create a steep learning curve, while its Modern control scheme and configurable settings offer concrete opportunities for supporting beginners. A game-specific knowledge base was used to ground responses in relevant information.

## 1) 연구 배경

초보자는 게임을 시작할 때 조작법, 메뉴 위치, 용어와 규칙을 함께 익혀야 합니다. 본 연구는 상업용 게임에서 LLM 챗봇이 질문의 맥락에 맞는 정보를 제공해 이러한 학습 과정을 지원할 수 있는지 탐색했습니다. 복잡한 조작으로 진입 장벽이 있으면서도 모던 컨트롤과 다양한 설정 옵션을 제공하는 Street Fighter 6를 대상 게임으로 선정하고, 게임 지식 DB를 구축해 응답의 근거로 활용했습니다.

## 2) System Overview

The prototype was implemented in Python as a Discord bot using the GPT-4 Turbo API. LangChain and FAISS support game-knowledge retrieval, Google STT/TTS enables voice interaction, and YouTube search and image-processing features provide additional ways to access information.

### (1) Retrieval and Response Generation

Game documents are split into chunks, converted into embeddings, and stored in a FAISS vector store. Relevant information is retrieved for the player’s question and incorporated into the prompt used to generate a response. This RAG pipeline was intended to reduce reliance on the model’s pretrained knowledge and ground answers in Street Fighter 6 information. Evaluation still identified retrieval failures and hallucinations.

### (2) Game Knowledge Database

The database was compiled through web crawling and manual collection of in-game information, using the Modern control type as its baseline. It covers tutorials and guides, setting descriptions and menu paths, battle modes and HUD elements, and beginner tips and combos for Ryu and Ken. This scope provides a concrete reference for control and menu questions while also limiting the knowledge available for retrieval.

## 2) 시스템 구성

Python으로 Discord 봇을 구현하고 GPT-4 Turbo API를 연동했습니다. LangChain과 FAISS로 게임 지식을 검색하며, Google STT/TTS 기반 음성 입출력, YouTube 검색, 이미지 처리 기능을 추가했습니다.

### (1) 검색 및 응답 생성

게임 문서를 청크로 나누고 임베딩 벡터로 변환해 FAISS 벡터 스토어에 저장했습니다. 플레이어의 질문과 관련된 정보를 검색한 뒤 프롬프트에 포함해 답변을 생성합니다. 모델의 사전 학습 지식에만 의존하지 않고 Street Fighter 6 정보를 근거로 응답하도록 RAG를 적용했으며, 평가에서는 검색 실패와 환각이 여전히 발생하는 사례도 확인했습니다.

### (2) 게임 지식 데이터베이스

모던 컨트롤 타입을 기준으로 게임 내 정보를 수기로 정리하고 웹 크롤링 데이터를 함께 수집했습니다. 튜토리얼과 가이드, 옵션 설명 및 메뉴 경로, 배틀 모드와 HUD, 류·켄의 콤보와 초보자용 팁을 포함했습니다. 조작법과 메뉴 질문에 필요한 정보를 구조화하는 한편, 수집한 게임 지식의 범위가 검색 가능한 정보의 범위가 됩니다.

## 3) Interaction Features

### (1) Text-based Questions

Players invite GAIA to a Discord channel and use `/ask` to request information about controls, settings, or gameplay. For example, a player can ask how to switch to the Modern control type and receive an answer based on retrieved game information.

### (2) Voice Interaction

The `/voice` command supports spoken questions and spoken responses through Google speech-to-text and text-to-speech. This provides an alternative to typing while operating a game controller.

### (3) Multimedia Assistance

The `/youtube` command searches for relevant tutorial videos using YoutubeSearch. Image-related commands support screenshot analysis and related-image search. These features complement text-based guidance when players want visual examples or help interpreting a game screen.

## 3) 인터랙션 기능

### (1) 텍스트 기반 질문

플레이어는 자신의 Discord 채널에 GAIA를 초대한 뒤 `/ask`로 조작법, 설정, 플레이 방법을 질문할 수 있습니다. 예를 들어 모던 컨트롤로 변경하는 방법을 물으면, 검색된 게임 정보를 바탕으로 응답합니다.

### (2) 음성 인터랙션

`/voice` 명령어로 질문을 말하고 답변을 음성으로 들을 수 있도록 Google 음성 인식(STT)과 음성 합성(TTS)을 연동했습니다. 게임 컨트롤러를 조작하는 상황에서 텍스트 입력을 대신할 수 있는 상호작용 방식입니다.

### (3) 멀티미디어 지원

`/youtube` 명령어는 YoutubeSearch를 이용해 관련 튜토리얼 영상을 검색합니다. 이미지 관련 명령어로 스크린샷 분석과 관련 이미지 검색도 지원합니다. 시각적 예시나 게임 화면 해석이 필요한 상황에서 텍스트 설명을 보완하도록 구성했습니다.

## 4) Evaluation and Findings

### (1) Evaluation Setup

Three researchers who were newcomers to Street Fighter 6 played its versus mode and collected 19 questions entered into the prototype. The same researchers wrote expected answers containing the intended game information. Generated responses were compared with these references using ROUGE-1 for word overlap and RDASS for semantic similarity. 

### (2) Response Similarity Results

The HCIK paper reports the following mean scores. These are similarity measures, not percentages of correct answers.

| Answer group | Questions | ROUGE-1 | RDASS |
| --- | ---: | ---: | ---: |
| All answers | 19 | 0.210 | 0.214 |
| Top three answers | 3 | 0.348 | 0.347 |
| Bottom three answers | 3 | 0.046 | 0.060 |

<!-- ### (3) Error Analysis and Next Steps

Questions about explicit action sequences or button inputs tended to receive higher similarity scores. However, one highly ranked answer about changing control settings gave instructions that did not work in the game. Similarity to a reference therefore did not guarantee practical correctness.

- **Retrieval failure:** GAIA reported that character-guide information was unavailable even though related information existed in the database.
- **Additional information:** An answer correctly stated that a requested color setting was unavailable, but added other instructions and received low reference-similarity scores.
- **Hallucination:** An answer about Ryu’s Shoryuken did not follow the database information and scored 0 on both metrics.

The paper identifies evaluation with actual novice users and use of conversation history for more context-aware responses as future work. These findings also show why automated similarity scores need to be checked against what actually works in the game. -->

## 4) 평가 및 분석 결과

### (1) 평가 방법

Street Fighter 6 초보자에 해당하는 **연구진 3명**이 대전 모드를 플레이하면서 프로토타입에 입력한 질문 **19개**를 수집했습니다. 동일한 연구진이 질문 의도에 맞는 게임 정보를 담은 기대 답변을 작성하고, 생성 답변과의 단어 중복도를 ROUGE-1으로, 의미적 유사도를 RDASS로 비교했습니다.

### (2) 응답 유사도 평가 결과

HCIK 논문에 보고한 평균 점수는 다음과 같습니다. 아래 수치는 기대 답변과의 유사도를 나타냅니다.

| 평가 대상 | 질문 수 | ROUGE-1 | RDASS |
| --- | ---: | ---: | ---: |
| 전체 답변 | 19 | 0.210 | 0.214 |
| 상위 3개 답변 | 3 | 0.348 | 0.347 |
| 하위 3개 답변 | 3 | 0.046 | 0.060 |

<!-- ### (3) 오류 분석 및 개선 방향

명확한 행동 순서나 입력값을 묻는 질문은 상대적으로 높은 유사도 점수를 얻었습니다. 다만 조작키 설정 위치를 안내한 상위권 답변도 실제 게임에서 그대로 따라 했을 때 작동하지 않았습니다. 기대 답변과의 유사도가 실제 조작의 정확성을 보장하지 않는 사례입니다.

- **검색 실패:** DB에 캐릭터 가이드 관련 정보가 있었지만, 질문에 해당하는 정보가 없다고 응답했습니다.
- **추가 정보 생성:** 요청한 색감 설정이 불가능하다는 사실은 맞게 답했으나, 다른 설정 안내를 추가해 기대 답변과의 유사도가 낮게 나타났습니다.
- **환각:** 류의 소류겐 조작법에 대해 DB 정보와 무관한 답변을 생성해 두 지표 모두 0점을 기록했습니다.

논문에서는 실제 초보자가 GAIA를 이용하는 상황에서의 사용자 평가와, 대화 기록을 활용한 맥락 기반 응답 개선을 후속 과제로 제시했습니다. 자동 평가 점수와 함께 게임 안에서 실제로 작동하는 안내인지 확인할 필요성도 도출했습니다. -->

## 5) Related CHI Study and Design Implications

### (1) Study of Players’ Adaptation Processes

In CHI 2025 Late Breaking Work paper, five experienced players with disabilities participated in a pre-survey and approximately two-hour semi-structured interviews. Thematic analysis identified **three themes and ten subthemes**, covering gameplay difficulties, coping strategies, and resources. This study examined players’ lived experiences and adaptation processes; it was separate from the GAIA prototype evaluation.

### (2) Findings and Implications

Participants adapted through repeated experimentation: changing game settings, developing personal playstyles, using assistive tools, and seeking help from others. The analysis examined how individual, social, cultural, and game-environment resources supported continued play or contributed to a decision to move to another game. Its findings suggest that accessibility support should help players discover resources and develop their own strategies while preserving the challenge they want from a game. For future AI assistance, this points toward understanding each player’s context and connecting them with suitable settings, information, and support. 

## 5) 관련 CHI 연구 및 설계 시사점

### (1) 플레이어의 적응 과정 연구

CHI 2025 Late Breaking Work 논문에서는 장애가 있는 숙련 플레이어 **5명**을 대상으로 사전 설문과 약 **2시간의 반구조화 인터뷰**를 진행했습니다. 주제 분석을 통해 게임 플레이의 어려움, 대처 전략, 활용 자원에 관한 **3개 주제와 10개 하위 주제**를 도출했습니다. 플레이어의 경험과 적응 과정을 다룬 질적 연구이며, GAIA 프로토타입 평가와는 별도의 연구입니다.

### (2) 주요 결과와 시사점

참여자들은 게임 설정 변경, 자신만의 플레이 방식 개발, 보조 도구 활용, 다른 플레이어의 도움 등을 반복적으로 시도하며 어려움에 적응했습니다. 개인적·사회적·문화적 자원과 게임 환경의 자원이 플레이 지속 또는 다른 게임으로의 이동에 어떻게 연결되는지 분석했습니다. 이를 통해 플레이어가 원하는 도전 경험을 유지하면서, 활용 가능한 자원을 발견하고 자신에게 맞는 전략을 세울 수 있도록 지원할 필요성을 확인했습니다. 향후 AI 지원 시스템에는 플레이어의 상황을 이해하고 적절한 설정, 정보, 지원 자원으로 연결하는 설계가 필요하다는 시사점을 제공합니다.
<!-- gaia-papers:start -->

## 6) Research Papers

<div class="technical-report-viewer" data-document="gaia-hcik">
  <div class="pdf-deck-header"><div class="pdf-deck-title">[HCIK 2025] RAG-Enhanced LLM Chatbot for Game Accessibility: Development and Evaluation of GAIA</div></div>
  <iframe src="/pdf/HCI%20Korea_%EA%B2%8C%EC%9E%84%20%EC%A0%91%EA%B7%BC%EC%84%B1%20%ED%96%A5%EC%83%81%EC%9D%84%20%EC%9C%84%ED%95%9C%20RAG%20%EC%A0%81%EC%9A%A9%20LLM%20%EC%B1%97%EB%B4%87%20GAIA%20%EA%B0%9C%EB%B0%9C%20%EB%B0%8F%20%ED%8F%89%EA%B0%80.pdf" title="[HCIK 2025] RAG-Enhanced LLM Chatbot for Game Accessibility: Development and Evaluation of GAIA" loading="lazy"></iframe>
  <div class="technical-report-actions">
    <a href="/pdf/HCI%20Korea_%EA%B2%8C%EC%9E%84%20%EC%A0%91%EA%B7%BC%EC%84%B1%20%ED%96%A5%EC%83%81%EC%9D%84%20%EC%9C%84%ED%95%9C%20RAG%20%EC%A0%81%EC%9A%A9%20LLM%20%EC%B1%97%EB%B4%87%20GAIA%20%EA%B0%9C%EB%B0%9C%20%EB%B0%8F%20%ED%8F%89%EA%B0%80.pdf" target="_blank" rel="noopener noreferrer">Open PDF ↗</a>
  </div>
</div>

<div class="technical-report-viewer" data-document="gaia-chi">
  <div class="pdf-deck-header"><div class="pdf-deck-title">[CHI 2025 Late Breaking Work] Press Start to Continue: A Thematic Analysis of the Iterative Process of Hardcore Players with Disabilities Adapting to Gameplay Difficulties</div></div>
  <iframe src="/pdf/CHI_LBW_Press%20Start%20to%20Continue.pdf" title="[CHI 2025 Late Breaking Work] Press Start to Continue: A Thematic Analysis of the Iterative Process of Hardcore Players with Disabilities Adapting to Gameplay Difficulties" loading="lazy"></iframe>
  <div class="technical-report-actions">
    <a href="/pdf/CHI_LBW_Press%20Start%20to%20Continue.pdf" target="_blank" rel="noopener noreferrer">Open PDF ↗</a>
  </div>
</div>

## 6) 논문 원문

<div class="technical-report-viewer" data-document="gaia-hcik">
  <div class="pdf-deck-header"><div class="pdf-deck-title">[HCIK 2025] 게임 접근성 향상을 위한 RAG 적용 LLM 챗봇 GAIA 개발 및 평가</div></div>
  <iframe src="/pdf/HCI%20Korea_%EA%B2%8C%EC%9E%84%20%EC%A0%91%EA%B7%BC%EC%84%B1%20%ED%96%A5%EC%83%81%EC%9D%84%20%EC%9C%84%ED%95%9C%20RAG%20%EC%A0%81%EC%9A%A9%20LLM%20%EC%B1%97%EB%B4%87%20GAIA%20%EA%B0%9C%EB%B0%9C%20%EB%B0%8F%20%ED%8F%89%EA%B0%80.pdf" title="[HCIK 2025] 게임 접근성 향상을 위한 RAG 적용 LLM 챗봇 GAIA 개발 및 평가" loading="lazy"></iframe>
  <div class="technical-report-actions">
    <a href="/pdf/HCI%20Korea_%EA%B2%8C%EC%9E%84%20%EC%A0%91%EA%B7%BC%EC%84%B1%20%ED%96%A5%EC%83%81%EC%9D%84%20%EC%9C%84%ED%95%9C%20RAG%20%EC%A0%81%EC%9A%A9%20LLM%20%EC%B1%97%EB%B4%87%20GAIA%20%EA%B0%9C%EB%B0%9C%20%EB%B0%8F%20%ED%8F%89%EA%B0%80.pdf" target="_blank" rel="noopener noreferrer">PDF 열기 ↗</a>
  </div>
</div>

<div class="technical-report-viewer" data-document="gaia-chi">
  <div class="pdf-deck-header"><div class="pdf-deck-title">[CHI 2025 Late Breaking Work] Press Start to Continue: A Thematic Analysis of the Iterative Process of Hardcore Players with Disabilities Adapting to Gameplay Difficulties</div></div>
  <iframe src="/pdf/CHI_LBW_Press%20Start%20to%20Continue.pdf" title="[CHI 2025 Late Breaking Work] Press Start to Continue: A Thematic Analysis of the Iterative Process of Hardcore Players with Disabilities Adapting to Gameplay Difficulties" loading="lazy"></iframe>
  <div class="technical-report-actions">
    <a href="/pdf/CHI_LBW_Press%20Start%20to%20Continue.pdf" target="_blank" rel="noopener noreferrer">PDF 열기 ↗</a>
  </div>
</div>

<!-- gaia-papers:end -->

<!--
---

## Role & Tech Stack

This was a team research project; my role centered on the RAG-based chatbot system, combining GPT-4 Turbo with a LangChain retrieval pipeline and FAISS vector database within the Discord bot architecture.
본 연구는 팀 프로젝트로 진행되었으며, 저는 GPT-4 Turbo에 LangChain 검색 파이프라인과 FAISS 벡터 데이터베이스를 결합한 RAG 기반 챗봇 시스템을 Discord 봇 아키텍처로 구현하는 역할을 맡았습니다.

- **AI / LLM Pipeline:** GPT-4 Turbo, RAG (Retrieval-Augmented Generation), LangChain, FAISS vector database
- **Platform / Interaction:** Discord bot, STT (Speech-to-Text), TTS (Text-to-Speech)
- **Evaluation:** ROUGE-1, RDASS
-->
