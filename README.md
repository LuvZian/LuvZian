<picture>
  <source media="(max-width: 600px)" srcset="assets/workspace/header-mobile.webp" />
  <img src="assets/workspace/header.webp" width="960" alt="Zian's Workspace. 김선아 | LuvZian. Full-Stack Developer. From curiosity to meaningful experiences. A little curiosity, one more commit. 청록색 눈을 가진 검은 고양이가 옆에 있습니다." />
</picture>

[About](#about) · [Projects](#projects) · [Tech Stack](#tech-stack) · [Activity](#activity) · [Education](#education) · [Contact](#contact)

<a name="about"></a>

## `> whoami`

**사용자의 경험에서 문제를 발견하고, 서비스 기획부터 UI/UX 설계, 프론트엔드와 백엔드 구현까지 연결하는 풀스택 개발자입니다.**

직접 겪은 불편함에서 출발해 사용자가 거치는 흐름을 그려 봅니다. 문제의 원인과 설계 이유를 팀과 공유하고, 수정하고 확장하기 쉬운 구조를 고민합니다. 낯선 기술은 작은 실험으로 익힙니다.

<a name="projects"></a>

## `> ls ./projects`

### PawMento | 포멘토

반려동물의 생애 전반을 기록하고 소중한 추억을 보존하는 AI 기반 반려동물 기록·추모 플랫폼

**팀 리더** · 5인 팀 · 2026.11–12

<a href="https://pawmento.newlecture.com/">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/workspace/pawmento-mobile.webp" />
    <img src="assets/workspace/pawmento.webp" width="880" alt="포멘토 모바일 홈 화면. 반려동물의 사진으로 만든 기록과 오늘의 질문을 볼 수 있습니다." />
  </picture>
</a>

- **기획·UI/UX** · 반려동물의 일상과 기억을 다시 보는 흐름을 설계하고, 일기·질문·기억의 정원 화면을 구현했습니다. [모바일 화면 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/241)
- **풀스택 개발** · 일기와 오늘의 질문에 사진·음성을 첨부할 수 있도록 화면을 API에 연동했습니다. [일기 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/431) · [질문 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/552)
- **위치정보 동의** · 저장 직전에 동의 상태를 재확인하고, 철회 시 일기와 사진을 보존하면서 위치·지도 핀을 지우도록 구현했습니다. [저장 검증 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/1122) · [철회 처리 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/1135)

`Java` `Spring Boot` `PostgreSQL` `TypeScript` `Next.js` `PWA`

[서비스](https://pawmento.newlecture.com/) · [GitHub](https://github.com/likelion-backendschool-9th/pawmento) · [내 PR](https://github.com/likelion-backendschool-9th/pawmento/pulls?q=is%3Apr+author%3ALuvZian)

### DevMozip | 데브모집

AI 맞춤형 개발자 매칭과 프로젝트 모집, 개발자 SNS를 결합한 통합 협업 플랫폼

**프로젝트 모집·협업 기능 개발** · 4인 팀 · 2026.10–11 · 배포 종료

<a href="https://github.com/likelion-backendschool-9th/DevMozip#서비스-화면">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/workspace/devmozip-mobile.webp" />
    <img src="assets/workspace/devmozip.webp" width="880" alt="데브모집 프로젝트 모집 화면. 직군과 기술 스택으로 모집 공고를 검색할 수 있습니다." />
  </picture>
</a>

- **모집·협업** · 공고 작성부터 지원·승인과 팀원 관리까지 연결했습니다. 참여 이력과 종료 후 리뷰가 프로필에 반영되도록 구현했습니다. [지원·팀원 관리](https://github.com/likelion-backendschool-9th/DevMozip/blob/develop/docs/project-applications.md) · [활동 연동 PR](https://github.com/likelion-backendschool-9th/DevMozip/pull/124)
- **제출본 보존** · 원본 포트폴리오가 수정돼도 지원 당시 내용을 확인할 수 있도록, 지원서와 JSONB 스냅샷을 한 트랜잭션에 저장했습니다. [구현 커밋](https://github.com/likelion-backendschool-9th/DevMozip/commit/ccd690d6)

`Java` `Spring Boot` `PostgreSQL` `TypeScript` `Next.js`

[GitHub](https://github.com/likelion-backendschool-9th/DevMozip) · [내 PR](https://github.com/likelion-backendschool-9th/DevMozip/pulls?q=is%3Apr+author%3ALuvZian)

<a name="tech-stack"></a>

## Tech Stack

<p>
  <strong>Backend</strong><br />
  <img src="assets/stack/java.png" height="24" alt="Java" />
  <img src="assets/stack/spring-boot.png" height="24" alt="Spring Boot" />
  <img src="assets/stack/spring-data-jpa.png" height="24" alt="Spring Data JPA" />
  <img src="assets/stack/spring-security.png" height="24" alt="Spring Security" />
</p>
<p>
  <strong>Frontend</strong><br />
  <img src="assets/stack/javascript.png" height="24" alt="JavaScript" />
  <img src="assets/stack/typescript.png" height="24" alt="TypeScript" />
  <img src="assets/stack/react.png" height="24" alt="React" />
  <img src="assets/stack/nextjs.png" height="24" alt="Next.js" />
</p>
<p>
  <strong>Database &amp; Infrastructure</strong><br />
  <img src="assets/stack/postgresql.png" height="24" alt="PostgreSQL" />
  <img src="assets/stack/docker.png" height="24" alt="Docker" />
  <img src="assets/stack/docker-compose.png" height="24" alt="Docker Compose" />
</p>
<p>
  <strong>Design &amp; Collaboration</strong><br />
  <img src="assets/stack/git.png" height="24" alt="Git" />
  <img src="assets/stack/github.png" height="24" alt="GitHub" />
  <img src="assets/stack/figma.png" height="24" alt="Figma" />
</p>

<a name="activity"></a>

## GitHub Activity

<a href="https://github.com/LuvZian?tab=overview"><img src="assets/workspace/activity.webp" width="660" alt="GitHub 공개 기여 그래프. 2026년 6월 21일부터 12월 16일까지 1,131건의 기여가 42일에 걸쳐 기록됐습니다." /></a>

[최신 활동 보기](https://github.com/LuvZian?tab=overview)

<a name="education"></a>

## Education

- **소프트웨어공학 전공**
- **멋쟁이사자처럼 | 백엔드 부트캠프 26기** · Java & Spring · 2026.07–2026.12 수료

<a name="contact"></a>

## Contact

[GitHub · @LuvZian](https://github.com/LuvZian)

<img src="assets/workspace/footer.webp" width="670" alt="작업실 한편에서 쉬는 검은 고양이. A little curiosity, one more commit." />
