<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uogm-ai-research-hub/.github/main/brand/lockup-dark.svg">
    <img src="https://raw.githubusercontent.com/uogm-ai-research-hub/.github/main/brand/lockup.svg" alt="UoGM AI Research Hub: Perception, Intelligence, Autonomy and Trust" width="640">
  </picture>
</p>

<p align="center">
  AI research at the <a href="https://greatermanchester.ac.uk/">University of Greater Manchester</a>, Bolton, United Kingdom
</p>

---

We build AI systems that perceive, reason and act in the physical world, and that state how far their output can be
trusted. Our work runs on real robots and edge hardware, not only on benchmarks.

### Research areas

| | |
|---|---|
| **Perception** | Spatial relationships between objects, open-vocabulary detection and tracking, RGB-D scene understanding |
| **Intelligence** | Robot cognition: scene memory, grounded dialogue, answering questions about what a robot has seen |
| **Autonomy** | Navigation, exploration and safety layers for mobile robots and aerial platforms |
| **Trust** | Calibrated outputs with guaranteed error rates, abstention when the evidence is insufficient |

### Projects

<a href="https://github.com/uogm-ai-research-hub/cognitus"><img src="https://raw.githubusercontent.com/uogm-ai-research-hub/cognitus/main/media/promo/architecture.png" alt="COGNITUS platform: versioned modules behind typed ROS 2 interfaces" width="100%"></a>

**[COGNITUS](https://github.com/uogm-ai-research-hub/cognitus)**: a modular cognitive platform for robots. It perceives a room with an RGB-D camera, measures the
spatial relations between objects, remembers what it saw, talks about it and acts on spoken requests. Perception,
memory, speech and motion run on the robot's own computer; only text reaches the language model. Each module version
is defined by a paper, and every paper folder reproduces its tables from stored results.

| Paper | Module |
|---|---|
| [A Real-time Spatial Relationship Modelling Framework for Autonomous Systems on Edge Devices](https://github.com/uogm-ai-research-hub/cognitus/tree/main/papers/01-real-time-spatial-relations) | `srm-v1` |
| [Depth-Aware Spatial Relationship Modelling Framework for Real-time Perception and Decision](https://github.com/uogm-ai-research-hub/cognitus/tree/main/papers/02-depth-aware-spatial-relations) | `srm-v2` |
| [Measured or Unknown: Selective Extraction of Spatial Relations between Objects from a Single RGB-D Image](https://github.com/uogm-ai-research-hub/cognitus/tree/main/papers/03-selective-relation-extraction) | `srm-v3`, `srm-v4` |
| [Measurement-Grounded Abstention for Trustworthy Embodied Question Answering in Ambient Intelligence Environments](https://github.com/uogm-ai-research-hub/cognitus/tree/main/papers/04-measurement-grounded-abstention) | `answer-v2` |
| [Hierarchical Object Naming With a Guaranteed Error Rate for Trustworthy Autonomous Robot Perception](https://github.com/uogm-ai-research-hub/cognitus/tree/main/papers/05-hierarchical-object-naming) | `naming-v2` |

### Code and reproducibility

Every paper from the hub links a repository here with the code, the commands that reproduce its tables and figures,
and instructions to fetch the public datasets it uses.

### People

- Erhan Arslan
- Naveed Islam
