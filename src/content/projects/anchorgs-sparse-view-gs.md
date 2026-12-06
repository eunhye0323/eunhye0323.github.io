---
title: "WarpinGS: Real-View-Guided Pseudo-View Generation and Supervision for Sparse-View Gaussian Splatting"
titleKo: "관측 영상 기반 가상 시점 생성 및 감독을 활용한 희소 시점 가우시안 스플래팅"
categories: [Diffusion Model, Gaussian Splatting, 3D Reconstruction]
thumbnail: /images/anchorgs_teaser.jpg
summary: |
  <span style="display:block; text-align:justify; word-break:keep-all;">
  I proposed WarpinGS, a sparse-view Gaussian splatting method for 3D surface reconstruction, as part of my master’s thesis research. By warping real input images into each target view and preserving observed regions in latent space, it guides generative synthesis to complete unobserved areas, mitigating hallucinations and improving cross-view consistency. From these consistent pseudo-views, I selectively extracted pixel-wise depth estimates to initialize and optimize the Gaussians without propagating geometric errors.
  </span>
  <br>
  <span style="display:block; text-align:justify; word-break:keep-all;">
  WarpinGS는 석사 학위 연구로 설계한 희소 시점(sparse-view) 기반의 3D 표면 복원 가우시안 스플래팅 프레임워크입니다. 생성 모델이 이미 관측된 영역까지 변형하거나 환각 현상을 유발하는 문제를 막기 위해, 실제 입력 이미지를 목표 시점으로 워핑하고 잠재 공간(latent space)에서 관측 영역을 고정한 채 미관측 영역만 생성하도록 제어했습니다. 이를 통해 시점 간 일관성을 확보하고, 합성된 영상에서 신뢰도 높은 깊이 추정값을 픽셀 단위로 선별해 가우시안의 초기화와 최적화에 활용했습니다.
  </span>
badge: "Research"
accent: "research"
date: 2026-09-01
periodEn: "2026.07 – 2026.12 (6 months)"
periodKo: "2026.07 – 2026.12 (6개월)"
externalUrl: "https://eunhye0323.github.io/WarpinGS/"
section: "research"
shortTitle: "WarpinGS"
roleEn: "M.S. thesis research (ongoing)"
roleKo: "석사 학위 연구 (진행 중)"
stack: ["Gaussian Splatting", "G4Splat", "Scale-invariant depth loss", "Plane fitting"]
resultEn: "Initial AnchorGS experiments vs. G4Splat (12 scenes): Chamfer Distance 6.71 → 6.04 cm, F-Score 65.66 → 68.39%"
resultKo: "초기 AnchorGS 실험에서 G4Splat 대비(12개 장면): Chamfer Distance 6.71 → 6.04cm, F-Score 65.66 → 68.39%"
contribution: 100
---

![AnchorGS teaser](/images/anchorgs_teaser.jpg)

## Initial AnchorGS experiments

Recent sparse-view Gaussian Splatting methods supplement limited input observations with pseudo-views synthesized by generative models, but inaccurate geometric supervision can degrade surface reconstruction. G4Splat refines depth from real and generated views with shared planar constraints; the resulting surfaces may look flat and plausible while their positions or orientations differ from the ground truth, and these errors persist across reconstruction rounds.

**AnchorGS** maintains real-view chart depths as a geometric reference across reconstruction rounds:

1. **Persistent real-view depth supervision:** a constant-weight, scale-invariant log-depth loss on the chart depth before plane refinement.
2. **Real-anchored depth targets for generated views:** planes are fitted using only 3D points from real-view chart depths, and ray–plane intersections give the depth targets.
3. **Geometry-gated use:** targets are used for depth supervision when real-view points lie close to the fitted plane, and for Gaussian initialization when they fit even more closely.

## 초기 AnchorGS 실험

최근 Sparse-View Gaussian Splatting 방법들은 부족한 입력 관측을 생성 모델로 합성한 pseudo-view로 보완하지만, 부정확한 기하 슈퍼비전은 표면 재구성 품질을 떨어뜨릴 수 있습니다. G4Splat은 실제 뷰와 생성된 뷰의 깊이를 공유 평면 제약으로 반복 보정하는데, 그 결과 표면이 평평하고 그럴듯해 보여도 위치나 방향이 실제와 다를 수 있으며, 이 오차가 이후 재구성 라운드까지 이어집니다.

**AnchorGS**는 실제 뷰의 chart depth를 재구성 라운드 전반에 걸친 기하학적 기준으로 유지합니다.

1. **실제 뷰 깊이 슈퍼비전 유지:** 평면 보정 이전의 chart depth에 고정 가중치의 scale-invariant log-depth loss를 적용합니다.
2. **실제 뷰 기반 생성 뷰 깊이 타깃:** 실제 뷰 chart depth에서 얻은 3D 점만으로 평면을 피팅하고, 광선과 평면의 교차점으로 깊이 타깃을 구합니다.
3. **기하 적합도에 따른 선택적 사용:** 실제 뷰 점이 평면에 충분히 가까우면 깊이 슈퍼비전에, 더 가깝게 맞으면 Gaussian 초기 위치에도 사용합니다.

## AnchorGS results / 초기 실험 결과

5 input views, all 12 scenes (6 ScanNet++ + 6 Replica). / 입력 5장, 전체 12개 장면(ScanNet++ 6 + Replica 6).

| Method | CD ↓ (cm) | F-Score ↑ (%) | NC ↑ (%) | PSNR ↑ | SSIM ↑ | LPIPS ↓ |
|---|---|---|---|---|---|---|
| 2DGS | 11.55 | 61.91 | 62.70 | 15.76 | 0.718 | 0.305 |
| MAtCha | 11.02 | 63.13 | 78.89 | 15.54 | 0.724 | 0.285 |
| G4Splat | 6.71 | 65.66 | 81.48 | 21.61 | 0.826 | 0.244 |
| **AnchorGS** | **6.04** | **68.39** | **82.15** | **21.67** | **0.827** | **0.244** |

## Links

- [WarpinGS project page](https://eunhye0323.github.io/WarpinGS/)
