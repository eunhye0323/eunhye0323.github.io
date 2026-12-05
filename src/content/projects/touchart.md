---
title:  "TouchArt: Vibrotactile Interaction for Color Perception in Virtual Painting"
categories: [ Haptics, HCI ]
thumbnail: /images/TouchArt1.jpg
summary: "Vibrotactile feedback system enabling color perception through touch in virtual painting. Presented at IEEE World Haptics 2025."
badge: "Research"
date: 2025-06-01
periodEn: "2025.03 – 2025.07 (5 months)"
periodKo: "2025.03 – 2025.07 (5개월)"
section: "hci"
shortTitle: "TouchArt"
roleEn: "Built the haptic glove and Unity canvas (4-author team)"
roleKo: "햅틱 장갑 하드웨어·Unity 캔버스 개발 (4인 공동연구)"
stack: ["Unity", "Piezoelectric actuator", "Leap Motion Controller 2"]
resultEn: "IEEE WHC 2025 Hands-On Demonstration"
resultKo: "IEEE WHC 2025 Hands-On Demonstration 발표"
contribution: 30
---

**Project Period:** 2025.03 – 2025.07 (5 months)<br>**참여 기간:** 2025.03 – 2025.07 (5개월)

---

TouchArt is an interactive demonstration in which users perceive and explore color through touch. Wearing a lightweight haptic glove with a piezoelectric actuator, users paint on a virtual canvas and feel vibration signals that correspond to the colors they are working with.

TouchArt는 촉각으로 색을 인지하고 탐색하는 인터랙티브 데모입니다. 피에조 액추에이터가 장착된 경량 햅틱 장갑을 끼고 가상 캔버스에 그림을 그리면, 사용하는 색상에 대응하는 진동 신호를 손끝으로 느낄 수 있습니다.

This work was presented as a Hands-On Demonstration at the **IEEE World Haptics Conference (WHC) 2025**.

본 연구는 **IEEE World Haptics Conference (WHC) 2025**에서 Hands-On Demonstration으로 발표되었습니다.

<div style="display:flex; gap:20px; align-items:flex-start; flex-wrap:wrap;">
  <img src="/images/TouchArt1.jpg"
       alt="TouchArt main image"
       style="width:48%; height:auto; border-radius:12px;">

  <img src="/images/TouchArt2.jpg"
       alt="TouchArt poster"
       style="width:48%; height:auto; border-radius:12px;">
</div>

---

## Publication

**TouchArt: Vibrotactile Interaction for Color Perception in Virtual Painting**  
IEEE World Haptics Conference (WHC) 2025, Hands-On Demonstration

---

## Demo Video

<p>
<div style="position:relative;padding-bottom:56.25%;height:0;">
<iframe
src="https://www.youtube.com/embed/tEviv-chHqI"
style="position:absolute;top:0;left:0;width:100%;height:100%;"
frameborder="0"
allowfullscreen>
</iframe>
</div>
</p>

---

## Project Overview

Visual art relies almost entirely on vision. TouchArt routes color through a different channel: users paint on a virtual canvas, feel the color they are painting with as vibration, and afterwards explore the painted regions by running a finger over them. Tactile feedback becomes an alternative sensory pathway into content that is normally visual only.

시각 예술은 대부분 시각에 의존합니다. TouchArt는 색이라는 시각 정보를 촉각으로 옮겼을 때 어떤 경험이 가능한지 살펴봅니다. 사용자는 가상 캔버스에 그림을 그리면서 지금 칠하는 색을 진동으로 느끼고, 완성한 그림 위를 손으로 훑으며 색이 칠해진 영역을 촉각으로 탐색합니다.

---

## System Architecture

### Hardware

The glove is a lightweight build with a piezoelectric actuator mounted on the forefinger, delivering localized vibration to the fingertip. A Leap Motion Controller 2 handles hand tracking for interaction with the virtual canvas.

장갑은 검지에 피에조 액추에이터를 부착한 경량 구조로, 손끝에 국소적인 진동 피드백을 전달합니다. 손 추적에는 Leap Motion Controller 2를 사용하여 가상 캔버스와 상호작용합니다.

### Software

The painting environment runs in Unity and maps color parameters to vibration parameters in real time. The mapping is grounded in cross-modal correspondence studies: red corresponds to a 20 Hz vibration, green to 200 Hz, and vibration intensity conveys brightness. These mappings are enough for users to tell colors apart by touch alone.

페인팅 환경은 Unity로 구현했으며, 색상 파라미터를 진동 파라미터에 실시간으로 매핑합니다. 매핑은 감각 간 대응 관계(cross-modal correspondence) 연구를 바탕으로 설계했습니다. 예를 들어 빨강은 20 Hz, 초록은 200 Hz 진동에 대응하고, 진동 강도는 색의 밝기를 나타냅니다. 이 매핑만으로도 촉각으로 색을 구분할 수 있습니다.

---

## Interaction Modes

### Paint Mode

Users paint on the virtual canvas while feeling, in real time, the vibration pattern of the color they have selected. The act of painting doubles as training: stroke by stroke, users build up associations between tactile signals and colors.

Paint Mode에서는 가상 캔버스에 그림을 그리는 동안 선택한 색상의 진동을 실시간으로 느낍니다. 그리는 과정 자체가 촉각 신호와 색상의 대응 관계를 익히는 학습이 됩니다.

---

### Exploration Mode

After finishing a painting, users read the canvas back through touch. When a finger lands on a painted region, the system detects the color at that point and plays the matching vibration, so regions can be identified and told apart by tactile cues alone.

그림을 완성한 뒤에는 캔버스를 촉각으로 다시 읽을 수 있습니다. 손이 닿은 지점의 색상을 시스템이 감지해 해당 색의 진동을 재생하므로, 촉각 단서만으로 색 영역을 구분할 수 있습니다.

---

## Research Contribution

TouchArt demonstrates tactile color representation as a form of sensory substitution. The work connects three threads: cross-modal perception between touch and color, haptic interaction for digital art, and accessible design that opens visual content to non-visual interaction.

TouchArt는 색을 촉각으로 표현하는 감각 대체(sensory substitution)의 한 사례입니다. 촉각과 색상 간 교차 감각 지각, 디지털 아트를 위한 햅틱 인터랙션, 시각 콘텐츠에 대한 비시각적 접근성 디자인이라는 세 가지 연구 주제와 맞닿아 있습니다.

<!--
---

## Role & Tech Stack

This was a team research project with three other co-authors, published at the IEEE World Haptics Conference (WHC) 2025; I was responsible for the piezoelectric haptic glove hardware and the Unity-based virtual canvas software.
본 연구는 IEEE World Haptics Conference (WHC) 2025에 발표된 4인 공동연구이며, 저는 피에조 액추에이터 기반 햅틱 장갑 하드웨어와 Unity 기반 가상 캔버스 소프트웨어 개발을 담당했습니다.

- **Hardware:** Piezoelectric actuator-based haptic glove, Leap Motion Controller 2 (hand tracking)
- **Software:** Unity, real-time color-to-vibration mapping based on cross-modal correspondence
-->
