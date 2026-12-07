<!--
  Astoris · GitHub profile
  status page style · zinc / signal orange
  Edit only the /NOW block for day-to-day changes.
-->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
    <img src="./assets/banner.svg" alt="Astoris - backend engineer growing into Site Reliability Engineering" width="900" />
  </picture>
</p>

<p align="center">
  <a href="https://github.com/greyfoundry">Greyfoundry</a>
  &nbsp;·&nbsp;
  <a href="https://astoris.dev">astoris.dev</a>
  &nbsp;·&nbsp;
  <a href="mailto:AstorisTheBrave@proton.me">email</a>
  &nbsp;·&nbsp;
  UK time
</p>

<p align="center"><strong>Backend engineer growing into Site Reliability Engineering.</strong></p>
<p align="center">I build observable services, automate the repetitive parts, and learn by operating real systems.</p>

<br />

Hey, I'm Astoris. A quick map before you scroll, because this account has two very different moods:

- **The serious work lives at [Greyfoundry](https://github.com/greyfoundry).** That's where projects get real users, release gates, security policies, and someone (me) answering the issues. [URSA](https://github.com/greyfoundry/ursa-android) is the one that has shipped.
- **This profile is my workbench.** The repos here are where I tinker: learning projects, half-built ideas, small tools I wrote to see how something works or how it breaks. Some are finished. Plenty aren't, and I'm fine with that.

If you only have a minute, go look at URSA.

<br />

### <sub><code>01 · CURRENT SIGNAL</code></sub>

<!-- NOW:START -->
```txt
building    ->  diszig - a native Zig SDK for Discord (Greyfoundry, planning)
working on  ->  Rostra - an all-in-one, sharded Discord bot (workbench, in progress)
learning    ->  SLOs and error budgets, incident response, Kubernetes, and IaC
```
<!-- NOW:END -->

<sub><em>I update this by hand. When it says "in progress", it really is.</em></sub>

<br />

### <sub><code>02 · THE SERIOUS WORK</code></sub>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/whoami-dark.svg" />
    <img src="./assets/whoami.svg" alt="Project status card: Greyfoundry holds the serious work with URSA released and diszig in planning, and this profile is the workbench with Rostra in progress" width="760" />
  </picture>
</p>

[Greyfoundry](https://github.com/greyfoundry) is my home for open source systems and tooling that I intend to look after for the long haul. Every project there carries its own security policy, contribution guide, and release process, and the org runs on least privilege access and written decisions. When something graduates from the workbench, it moves there.

#### [URSA](https://github.com/greyfoundry/ursa-android) · released

I run Uptime Kuma, and I wanted to know when things broke without opening a laptop or trusting Firebase with my alerts. URSA is the result: a native Android companion for Uptime Kuma with live monitor state, heartbeat history, multi-server support, and push notifications through UnifiedPush with no Google services and no relay.

It's also where I practise the SRE side of the job on something people actually depend on:

- **Reliability as a feature.** Sessions heal themselves after dropped connections, there's an offline last known view, and the app is verified against digest-pinned live Kuma instances.
- **Alerting people can act on.** Slow response alerts, certificate expiry reminders, and triage dashboards that point at the next useful action instead of a wall of red.
- **Release engineering and supply chain.** CI and CodeQL scanning, and every published build is signed with an SBOM and a provenance attestation attached. It's on [F-Droid](https://f-droid.org/packages/dev.astoris.ursa/) too.

`Kotlin` · `Jetpack Compose` · `Wear OS` · `Uptime Kuma` · `UnifiedPush` · `GitHub Actions`

[Source](https://github.com/greyfoundry/ursa-android) · [Latest release](https://github.com/greyfoundry/ursa-android/releases/latest) · [Security policy](https://github.com/greyfoundry/ursa-android/security/policy)

<br />

### <sub><code>03 · OPERATIONAL TOOLKIT</code></sub>

| Signal | Code | Data | Runtime and delivery |
|---|---|---|---|
| Prometheus, OpenTelemetry, Grafana, Uptime Kuma | Python, Go, TypeScript, Kotlin | PostgreSQL, Redis, ClickHouse | Linux, Docker, GitHub Actions |

<sub>These are tools I've used in public work. Not a percentage chart, and not a claim that I've mastered them.</sub>

#### The loop I keep coming back to

| observe | define | automate | learn |
|---|---|---|---|
| Measure what users feel and make failure visible. | Turn "it should be fast" into SLIs and SLOs with an error budget. | Kill toil and make recovery a script, not a memory. | Write blameless postmortems and feed what broke back into the design. |

<br />

### <sub><code>04 · LEARNING NEXT</code></sub>

The list below follows what SRE and production engineering teams at places like Google, Meta, Microsoft, Apple, and Amazon keep asking for: strong coding, distributed systems, and calm hands during incidents.

- **SLIs, SLOs, and error budgets.** Tying reliability to what users actually notice, and using the budget to decide when to ship and when to slow down.
- **Incident response and on-call.** Sensible alerting, clear runbooks, incident roles, and blameless postmortems that lead to real fixes.
- **Infrastructure as code.** Reproducible environments with OpenTofu or Terraform, reviewed like any other code.
- **Kubernetes and containers.** Enough depth to debug a broken rollout, without pretending YAML is the goal.
- **Linux and networking fundamentals.** Processes, memory, file systems, DNS, TCP, and TLS, so troubleshooting starts from first principles.
- **Distributed systems and capacity planning.** Load, latency, failure domains, and large system design with real numbers attached.
- **Secure delivery.** Least privilege, supply chain hygiene, and progressive rollouts that limit the blast radius.

<br />

### <sub><code>05 · OPEN SOURCE SIGNAL</code></sub>

#### GitHub metrics

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AstorisTheBrave/AstorisTheBrave/output/metrics-dark.svg" />
    <img alt="GitHub account metrics and a full-year contribution calendar for Astoris" src="https://raw.githubusercontent.com/AstorisTheBrave/AstorisTheBrave/output/metrics.svg" width="760" />
  </picture>
</p>

<sub>The metrics card is generated once a day and published as a static snapshot.</sub>

#### Languages across public work

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AstorisTheBrave/AstorisTheBrave/output/languages-dark.svg" />
    <img alt="Language share across Astoris's public owned repositories, measured by bytes rather than proficiency" src="https://raw.githubusercontent.com/AstorisTheBrave/AstorisTheBrave/output/languages.svg" width="760" />
  </picture>
</p>

<sub>The language card is generated once a day from public repository data. It describes the code, not the person.</sub>

<details>
  <summary><sub><code>after hours / contribution snake</code></sub></summary>
  <br />
  <p align="center">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AstorisTheBrave/AstorisTheBrave/output/github-snake-dark.svg" />
      <img alt="Contribution graph rendered as an animated snake" src="https://raw.githubusercontent.com/AstorisTheBrave/AstorisTheBrave/output/github-snake.svg" />
    </picture>
  </p>
</details>

<br />

### <sub><code>06 · QUOTE OF THE DAY</code></sub>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AstorisTheBrave/AstorisTheBrave/output/quote-dark.svg" />
    <img alt="Engineering quote of the day, rotated at midnight UK time" src="https://raw.githubusercontent.com/AstorisTheBrave/AstorisTheBrave/output/quote.svg" width="760" />
  </picture>
</p>

<sub>A deterministic daily note from a small curated set. No page view API calls.</sub>

<br />

### <sub><code>07 · CONTACT</code></sub>

I'm working toward an SRE role. The parts of the job I enjoy most are observability, owning a service end to end, automating the boring bits, and the quiet kind of engineering that makes systems easier to run at 3am. If that sounds like your team, I'd love to talk.

- **Serious projects:** [github.com/greyfoundry](https://github.com/greyfoundry)
- **Web:** [astoris.dev](https://astoris.dev)
- **Email:** [AstorisTheBrave@proton.me](mailto:AstorisTheBrave@proton.me)
- **Timezone:** UK time

<details>
  <summary><sub><code>$ man astoris</code></sub></summary>
  <br />

  ```txt
  NAME
        astoris - backend engineer following the signals toward SRE

  SYNOPSIS
        astoris [--observe] [--automate] [--learn]

  DESCRIPTION
        Ships the serious stuff under greyfoundry.
        Tinkers with everything else right here.

  PRINCIPLES
        make failure visible
        keep recovery boring
        write down what the system taught you

  SEE ALSO
        greyfoundry(7), ursa(1)

  STATUS
        learning in public; shipping carefully
  ```
</details>

<br />

<p align="center">
  <sub><code>observe -&gt; define -&gt; automate -&gt; learn</code></sub>
</p>
