---
title: "Generative AI–Based Baekja Painting Style Generation and Multi-User Collaborative Chaekgado Exhibition System"
titleKo: "백자 제작 및 다중 사용자 XR 책가도 전시 시스템"
categories: [Generative AI, XR, Media Wall, Cultural Heritage]
thumbnail: /images/arproj_re.jpg
summary: |
  <span style="display:block; text-align:justify; word-break:keep-all;">
  We proposed a multi-user XR exhibition inspired by Korean white porcelain and traditional chaekgado paintings with MBC C&I as part of a "Augmented reality" course at Graduate School of Metaverse, KAIST.
  As team lead, I developed the generative AI pipeline, and integrated it into the XR system. I used speech-to-text to transcribe the memories visitors shared and a large language model to turn those transcripts into image prompts. I then develop a Unity pipeline that maps the generated textures from generative model onto the porcelain vessels so visitors can arrange and view them together in XR.
  </span>
  <br>
  <span style="display:block; text-align:justify; word-break:keep-all;">
  KAIST 메타버스대학원 증강현실 프로젝트 교과목에서 MBC C&I 산학협력 프로젝트로 "백자 제작 및 다중 사용자 XR 책가도 전시 시스템"을 개발했습니다. 팀 리더로서 프로젝트를 총괄하며 생성형 AI 파이프라인을 개발하고 XR 시스템에 통합했습니다. 사용자가 텍스처 생성을 위한 기억을 음성으로 설명하면 STT와 LLM으로 이미지 프롬프트로 변환해 생성 모델로 텍스처를 생성하고, 생성 텍스처를 백자에 매핑하는 Unity 파이프라인을 구현해 XR에서 배치하고 감상하도록 연동했습니다.
  </span>
badge: "Research"
accent: "research"
date: 2025-12-01
periodEn: "2025.09 – 2025.12 (4 months)"
periodKo: "2025.09 – 2025.12 (4개월)"
section: "multimodal"
shortTitle: "Baekja & Chaekgado XR"
shortTitleKo: "백자·책가도 XR 전시"
roleEn: "Worked on the speech → LLM → texture generation pipeline"
roleKo: "음성 → LLM → 텍스처 생성 파이프라인 작업"
stack: ["STT", "LLM", "Generative PBR textures", "Custom shader", "Multi-user XR"]
contribution: 50
---


<div>
  <section class="lang-en">
    <h2>Project Overview</h2>
    <p>This research proposes a collaborative exntended reality content framework based on traditional Korean artifacts, namely Baekja, a Korean white porcelain, and Chaekgado, a Korean painting style featuring books and scholarly objects. Users’ spoken memories are transcribed into text using a speech-to-text(STT) model and subsequently employed as prompts for a generative artificial intelligence (AI) to create artworks in various artistic styles that reflect individual memories. The proposed system enables a meaningful multi-user collaborative extended reality (XR) experience by integrating users’ meaningful memory with Korean cultural heritage.</p>
    <p>Baekja (Korean white porcelain) and Chaekgado (paintings of books and scholarly objects on shelves) meet generative AI in this collaborative XR exhibition system. Instead of viewing artifacts passively, visitors speak about a personal memory; the system turns that narrative into an AI-generated texture and paints it onto a virtual porcelain vessel. Each finished piece is shelved in a shared Chaekgado-inspired bookcase, so the multi-user exhibition gradually accumulates into a collective “library of memories.”</p>
  </section>
  <section class="lang-ko">
    <h2>프로젝트 개요</h2>
    <p>본 프로젝트는 한국의 전통 백자와 책·문방구를 그린 회화 양식인 책가도를 기반으로 협업형 가상현실 콘텐츠 프레임워크를 제안합니다. 사용자가 말로 전달한 기억을 음성 인식(STT) 모델로 텍스트로 변환하고, 이를 생성형 AI의 프롬프트로 활용해 개인의 기억을 반영한 다양한 화풍의 작품을 제작합니다. 제안하는 시스템은 사용자에게 의미 있는 기억과 한국 문화유산을 결합해 다중 사용자 협업형 확장현실(XR) 경험을 제공합니다.</p>
    <p>한국 전통의 백자와 책가도를 생성형 AI와 몰입형 인터랙션으로 재해석한 협업형 XR 전시 시스템입니다. 관람자는 전시를 눈으로만 감상하는 대신 자신의 기억을 음성으로 들려주고, 시스템은 그 이야기를 AI 텍스처로 변환해 가상 백자 표면에 입힙니다. 완성된 백자는 책가도에서 영감을 받은 가상 책장에 하나씩 쌓이고, 다중 사용자 XR 공간은 점차 공동의 “기억의 도서관”이 되어 갑니다.</p>
  </section>
</div>
<div>
  <h3><span class="lang-en">System Overview</span><span class="lang-ko">시스템 개요</span></h3>
  <img src="/images/arproj_re.jpg" alt="Baekja and Chaekgado XR system architecture" style="width:90%;height:auto;margin-left:auto;margin-right:auto;clip-path:inset(0 2px 0 0 round 12px);" />
  <div class="lang-en">
</div>
<div>
  <h3><span class="lang-en">Project Demo Video</span><span class="lang-ko">프로젝트 시연 영상</span></h3>
<div style="position:relative;width:90%;aspect-ratio:16/9;margin-left:auto;margin-right:auto;">
  <iframe
    src="https://www.youtube.com/embed/elEqJJ3GKx0"
    title="Baekja and Chaekgado XR Project Demo"
    style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;"
    loading="lazy"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
    referrerpolicy="strict-origin-when-cross-origin"
    allowfullscreen>
  </iframe>
</div>
</div>

## 1) Background

### Chaekgado and Baekja

Chaekgado is a genre of Joseon-dynasty painting that depicts shelves filled with books alongside treasured scholarly and everyday objects, as if an entire bookcase had been carefully transplanted onto a folding screen. Historically, artists drew two major compositional types: one that explicitly draws a bookshelf structure across multi-panel screens, commonly eight or ten panels, and another that omits the shelf framework to present an orderly arrangement of books and objects across the picture plane. The genre was created by court painters and by artists recognized for everyday-life scenes, and it became popular across many social classes, showing it wasn’t limited to elites.

Baekja similarly originated as a practical vessel for storing food and daily items, but its role expanded over time as fabrication techniques and appreciation practices evolved. Defined by its muted whiteness and gentle sheen, Baekja provides a relatively open surface that does not prescribe a single, explicit narrative. This receptivity makes Baekja not only a functional container but also a medium through which meanings, such as emotions and personal memories, can be absorbed and consolidated. Leveraging these historical and cultural contexts, we present a connection between Chaekgado’s self-representational features and Baekja’s receptive surface, and develop a pipeline for applying memory-driven generative textures to porcelain to deliver personalized experiences.

Grounded in the concept of a self-representational Chaekgado, the system allows users to map their personal memories onto virtual porcelain as unique patterns. Once created, these objects are integrated into a shared virtual environment, forming an evolving collective library of memories.

## 1) 배경

### 책가도와 백자

책가도는 책과 소중한 문방구, 일상 사물이 놓인 책장을 묘사하는 조선시대 회화 장르로, 책장 전체를 병풍 위로 옮겨 놓은 듯한 구성을 보여줍니다. 역사적으로는 주로 두 가지 구도 유형이 사용되었습니다. 하나는 보통 8폭이나 10폭의 병풍에 책장 구조를 명확히 그리는 방식이며, 다른 하나는 책장의 틀을 생략하고 화면 전체에 책과 기물을 질서 있게 배치하는 방식입니다. 궁중 화원뿐 아니라 일상생활을 묘사하는 화가들도 책가도를 제작했으며, 다양한 사회 계층에서 인기를 얻었다는 점에서 특정 지배층에만 한정된 장르는 아니었습니다.

백자 역시 음식과 생활용품을 담는 실용적인 그릇에서 출발했지만, 제작 기술과 감상 방식이 발전하면서 그 역할이 확장되었습니다. 차분한 백색과 은은한 광택을 지닌 백자는 하나의 명시적인 이야기를 미리 규정하지 않는 열린 표면을 제공합니다. 이러한 수용성 덕분에 백자는 기능적인 용기인 동시에 감정과 개인적 기억 같은 의미를 받아들이고 담아내는 매체가 됩니다. 본 프로젝트는 이러한 역사적·문화적 맥락을 바탕으로 책가도의 자기표현적 특성과 백자의 수용적인 표면을 연결하고, 기억에 기반한 생성 텍스처를 도자기에 적용하는 파이프라인을 통해 개인화된 경험을 제공합니다.

자기표현적 책가도라는 개념을 바탕으로, 사용자는 자신의 기억을 고유한 패턴으로 만들어 가상 백자에 입힐 수 있습니다. 완성된 오브젝트는 공유 가상환경에 통합되어, 참여자의 기억이 계속 축적되는 공동의 기억 도서관을 형성합니다.

## 2) User Journey

The proposed XR experience is structured as a sequential user journey that guides users from spatial familiarization to personal memory externalization and collective reflection. Upon entering the XR environment, users are positioned in front of a Chaekgado-inspired bookshelf and surrounded by virtual Baekja objects, allowing them to become familiar with the spatial context. Users then select a porcelain object and place it at a desired location within the bookshelf, establishing a personal vessel for memory visualization. Following this, users verbally describe their most memorable life experience, which is captured through a Speech-to-Text process and automatically reformulated into a prompt for generative texture synthesis. Based on this prompt, the system generates painterly textures reflecting representative Western and Eastern art styles, which are mapped onto the selected porcelain object as three-dimensional surface textures. Users can interact with the completed artifact by rotating and examining it in detail, and subsequently explore porcelain objects created by other participants. Through this process, individual autobiographical memories are transformed into materialized artifacts and collectively accumulated within a shared “library of memories,” enabling personal experiences to extend into a communal cultural archive.

## 2) 사용자 경험 흐름

제안하는 XR 경험은 공간에 익숙해지는 단계부터 개인의 기억을 외부로 표현하고 함께 되돌아보는 단계까지 이어지는 순차적인 사용자 여정으로 구성됩니다. XR 환경에 입장한 사용자는 책가도에서 영감을 받은 책장 앞에 위치하며, 주변의 가상 백자 오브젝트를 둘러보면서 공간적 맥락에 익숙해집니다. 이후 백자 오브젝트 하나를 선택해 책장 안의 원하는 위치에 배치하고, 자신의 기억을 시각화할 그릇을 마련합니다. 다음으로 사용자는 삶에서 가장 기억에 남는 경험을 말로 설명합니다. 이 이야기는 음성 인식(Speech-to-Text) 과정을 통해 텍스트로 기록되고, 생성형 텍스처 합성을 위한 프롬프트로 자동 재구성됩니다. 시스템은 이 프롬프트를 바탕으로 서양과 동양의 대표적인 미술 양식을 반영한 회화적 텍스처를 생성하고, 이를 선택한 백자의 3차원 표면에 매핑합니다. 사용자는 완성된 작품을 회전시키거나 세부적으로 관찰하며 상호작용하고, 다른 참여자가 만든 백자도 탐색할 수 있습니다. 이러한 과정을 통해 개인의 자전적 기억은 구체적인 작품으로 표현되어 공유된 ‘기억의 도서관’에 함께 축적되며, 개인적 경험이 공동의 문화적 아카이브로 확장됩니다.

## 3) System Architecture

The system architecture for generating personalized Baekja surfaces from a user’s experiences is implemented as a multimodal pipeline that translates emotional narratives into material appearance. The pipeline consists of three primary stages: voice acquisition, semantic transformation, and visual synthesis.

### (1) Voice Acquisition

In the voice acquisition stage, the user verbally describes a personally meaningful memory or experience. The spoken narrative is captured and processed by an STT model. Rather than treating this step as mere transcription, the system emphasizes preserving affective nuance and salient descriptive tokens. The resulting text is then converted into a structured description that serves as an initial prompt for texture generation.

### (2) Semantic Transformation

The key concept of the architecture lies in the semantic transformation stage, which functions as a bridge between narrative meaning and visual-material attributes. A Large Language Model (LLM) analyzes the transcribed text to extract abstract sentiments and thematic concepts such as serenity, resilience, or warmth alongside symbolic motifs (e.g., moon, stars, fireflies). These semantic elements are systematically mapped to surface attributes of Baekja.

For example, a “warm” memory might be translated into a description such as “a smooth, milky-white glaze with subtle translucency,” whereas a narrative centered on a nocturnal scene might yield “deep cobalt-blue pigments and flowing, starlike patterns.” This stage formalizes subjective memory into a system-readable prompt for texture generation.

### (3) Visual Synthesis

In the visual synthesis stage, the generated prompt is passed to a generative model, such as a diffusion model, which produces high-resolution, tileable textures. The system outputs a set of Physically Based Rendering (PBR) maps, including albedo, bump, and normal maps, optionally augmented with roughness information.

These maps are then applied to a 3D digital model of Baekja via a custom shader, ensuring that the generated patterns conform naturally to the curved porcelain geometry. The resulting artifact acts as a visual metaphor for the user’s personal experience, completing the transformation from spoken narrative to a customized, materially expressive object.

## 3) 시스템 구조

사용자의 경험으로부터 개인화된 백자 표면을 생성하는 시스템은 감정이 담긴 이야기를 재질의 외관으로 변환하는 멀티모달 파이프라인으로 구현됩니다. 파이프라인은 음성 입력, 의미 변환, 시각 합성의 세 단계로 구성됩니다.

### (1) 음성 입력 단계

음성 입력 단계에서 사용자는 개인적으로 의미 있는 기억이나 경험을 말로 설명합니다. 입력된 이야기는 STT 모델로 처리됩니다. 이 과정은 단순한 음성 전사에 그치지 않고, 감정적 뉘앙스와 주요 묘사 표현을 보존하는 데 중점을 둡니다. 변환된 텍스트는 구조화된 설명으로 정리되어 텍스처 생성을 위한 초기 프롬프트로 사용됩니다.

### (2) 의미 변환 단계

아키텍처의 핵심은 이야기의 의미와 시각적·재질적 속성을 연결하는 의미 변환 단계입니다. 대규모 언어 모델(LLM)은 전사된 텍스트를 분석해 평온함, 회복력, 따뜻함과 같은 추상적인 감정과 주제, 달·별·반딧불 같은 상징적 모티프를 추출합니다. 이러한 의미 요소는 백자의 표면 속성에 체계적으로 매핑됩니다.

예를 들어 ‘따뜻한’ 기억은 ‘은은한 반투명성을 지닌 매끄러운 유백색 유약’으로, 밤 풍경을 중심으로 한 이야기는 ‘짙은 코발트블루 안료와 흐르는 듯한 별 모양 패턴’으로 표현될 수 있습니다. 이 단계에서는 주관적인 기억을 시스템이 처리할 수 있는 텍스처 생성 프롬프트로 구체화합니다.

### (3) 시각 합성 단계

시각 합성 단계에서는 생성된 프롬프트를 Diffusion Model과 같은 생성 모델에 전달해 고해상도의 반복 가능한 텍스처를 생성합니다. 시스템은 albedo, bump, normal map을 포함한 물리 기반 렌더링(PBR) 맵을 출력하며, 필요에 따라 roughness 정보를 추가합니다.

이 맵은 커스텀 셰이더를 통해 백자의 3D 디지털 모델에 적용되어 생성된 패턴이 도자기의 곡면 형상에 자연스럽게 맞도록 합니다. 완성된 결과물은 사용자의 개인적 경험을 시각적으로 표현하며, 음성으로 전달된 이야기를 개인화된 재질 표현을 갖춘 오브젝트로 변환합니다.

## 4) Style Variation Control

We present example textures generated using the memory-driven prompting approach described above. The first two samples demonstrate Western painting references: The Kiss by Gustav Klimt and Woman with a Parasol by Claude Monet. A key component of our system is that users can explicitly control the style variation, for example, the degree to which the generated output adheres to the original artwork’s visual identity.
In the example based on the style of The Kiss, the generation emphasizes Klimt’s signature gold-toned ornamentation and decorative patterns, resulting in a texture where the reference style remains clearly recognizable. In contrast, the example based on Woman with a Parasol places greater emphasis on the woman and the user’s memory rather than reconstructing the original background composition. The output is reconfigured primarily around colors and atmosphere derived from the user’s personal memory, producing a more interpretive result.

<figure style="width:81%;margin-left:auto;margin-right:auto;">
  <img src="/images/Fig4-1.png" alt="Gustav Klimt’s The Kiss Style" loading="lazy" style="width:100%;height:auto;margin-bottom:0;" />
  <figcaption style="text-align:center;">Gustav Klimt’s The Kiss Style</figcaption>
</figure>

<figure style="width:81%;margin-left:auto;margin-right:auto;">
  <img src="/images/Fig4-2.png" alt="Claude Monet’s Woman with a Parasol Style" loading="lazy" style="width:100%;height:auto;margin-bottom:0;" />
  <figcaption style="text-align:center;">Claude Monet’s Woman with a Parasol Style</figcaption>
</figure>

Our system is not limited to reproducing the reference artwork. Instead, it leverages extracted stylistic attributes such as pattern structures, brushstroke-like surface texture, and tonal palettes to generate a diverse range of outcomes under different variation settings. This approach generalizes beyond Western paintings. When users select Korean references such as Shin Saimdang’s Chochungdo or Jeong Seon’s Inwangjesaekdo, the generation process can incorporate elements such as calligraphic line flow, ink diffusion, the aesthetics of negative space, and landscape-specific textural cues.

<figure style="width:81%;margin-left:auto;margin-right:auto;">
  <img src="/images/Fig4-3.png" alt="Shin Saimdang’s Chochungdo Style" loading="lazy" style="width:100%;height:auto;margin-bottom:0;" />
  <figcaption style="text-align:center;">Shin Saimdang’s Chochungdo Style</figcaption>
</figure>

<figure style="width:81%;margin-left:auto;margin-right:auto;">
  <img src="/images/Fig4-4.png" alt="Jeong Seon’s Inwangjesaekdo Style" loading="lazy" style="width:100%;height:auto;margin-bottom:0;" />
  <figcaption style="text-align:center;">Jeong Seon’s Inwangjesaekdo Style</figcaption>
</figure>

## 4) 스타일 변형 제어

앞서 설명한 기억 기반 프롬프팅 방식으로 생성한 텍스처 예시입니다. 첫 두 예시는 구스타프 클림트의 「키스」와 클로드 모네의 「양산을 든 여인」을 참조한 결과입니다. 시스템의 핵심 기능은 사용자가 스타일 변형 정도를 직접 조절할 수 있다는 점입니다. 예를 들어 생성 결과가 참조 작품의 시각적 정체성을 얼마나 충실하게 따를지 설정할 수 있습니다.
「키스」를 참조한 예시에서는 클림트 특유의 금빛 장식과 장식적 패턴을 강조해, 생성된 텍스처에서도 원작의 스타일을 명확히 알아볼 수 있습니다. 반면 「양산을 든 여인」을 참조한 예시는 원작의 배경 구도를 재현하기보다 여인과 사용자의 기억에 더 큰 비중을 둡니다. 사용자의 개인적 기억에서 도출한 색채와 분위기를 중심으로 화면을 재구성해, 보다 해석적인 결과를 생성합니다.

<figure style="width:81%;margin-left:auto;margin-right:auto;">
  <img src="/images/Fig4-1.png" alt="구스타프 클림트의 「키스」 스타일" loading="lazy" style="width:100%;height:auto;margin-bottom:0;" />
  <figcaption style="text-align:center;">구스타프 클림트의 「키스」 스타일</figcaption>
</figure>

<figure style="width:81%;margin-left:auto;margin-right:auto;">
  <img src="/images/Fig4-2.png" alt="클로드 모네의 「양산을 든 여인」 스타일" loading="lazy" style="width:100%;height:auto;margin-bottom:0;" />
  <figcaption style="text-align:center;">클로드 모네의 「양산을 든 여인」 스타일</figcaption>
</figure>


시스템은 참조 작품을 재현하는 데 그치지 않습니다. 패턴 구조, 붓질을 연상시키는 표면 질감, 색조 등 추출된 스타일 속성을 활용해 변형 설정에 따라 다양한 결과를 생성합니다. 이러한 접근은 서양화뿐 아니라 한국 회화에도 적용됩니다. 신사임당의 「초충도」나 정선의 「인왕제색도」를 선택하면 서예적인 선의 흐름, 먹의 번짐, 여백의 미, 산수화 고유의 질감과 같은 요소를 생성 과정에 반영할 수 있습니다.

<figure style="width:81%;margin-left:auto;margin-right:auto;">
  <img src="/images/Fig4-3.png" alt="신사임당의 「초충도」 스타일" loading="lazy" style="width:100%;height:auto;margin-bottom:0;" />
  <figcaption style="text-align:center;">신사임당의 「초충도」 스타일</figcaption>
</figure>

<figure style="width:81%;margin-left:auto;margin-right:auto;">
  <img src="/images/Fig4-4.png" alt="정선의 「인왕제색도」 스타일" loading="lazy" style="width:100%;height:auto;margin-bottom:0;" />
  <figcaption style="text-align:center;">정선의 「인왕제색도」 스타일</figcaption>
</figure>

<!--
---

## Role & Tech Stack

For this project, I worked on the generative AI pipeline that converts visitors' spoken memories into personalized Baekja textures, spanning speech-to-text transcription, LLM-based semantic transformation, and generative visual synthesis integrated into the multi-user XR exhibition.
이 프로젝트에서는 방문자의 음성 기억을 개인화된 백자 텍스처로 변환하는 생성형 AI 파이프라인을 다루었으며, 음성 인식(STT), LLM 기반 의미 변환, 생성형 시각 합성을 다중 사용자 XR 전시 시스템에 통합하는 작업을 진행했습니다.

- **Voice & Language Pipeline:** Speech-to-Text (STT), LLM-based semantic/prompt transformation
- **Generative Visual Synthesis:** AI-generated PBR textures (albedo, bump, normal, roughness), custom shader-based surface mapping
- **XR Exhibition System:** Multi-user XR framework, shared Chaekgado-inspired virtual exhibition space
-->
