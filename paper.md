---
title: "SysTox-READY: Preparing Students and Scientists for Shared Research Infrastructure through Training in Security, FAIR Data, UNIX, and Digital Sobriety"
tags:
  - Python
  - elearning module
  - FAIR
  - ecology
  - cyberSecurity
  - UNIX
authors:
  - name: Karine Audouze
    orcid: 0000-0001-7525-4089
    affiliation: 1 
  - name: Theo Jamay
    orcid: 0000-0002-2818-6156
    affiliation: 1
  - name: the Systox Team
    affiliation: 1
  - name: Florence Jornod
    orcid: 0000-0001-7586-6819
    affiliation: 1
affiliations:
 - name: Université Paris Cité, Inserm, HealthFex, Paris, France.
   index: 1
date: 8 april 2026
bibliography: paper.bib
---

# Summary
Access to shared research computing infrastructures hosted on institutional servers is essential for modern science, yet many students and scientists begin using servers without the skills to do so safely, efficiently, or sustainably. This gap inspired the Inserm SysTox team’s experts in computational toxicology and bioinformatics from the University Paris Cité to develop SysTox-READY, a modular training program designed to ensure that users acquire essential foundational skills before being granted server access. The training targets a broad audience across career stages and is delivered in French and English. It introduces participants to four essential areas of practice:
1- Security basics: safe access and responsible practices on shared servers. This
module covers fundamental cybersecurity concepts considered essential for
working within a research team in academia. It is based on the guidelines
provided by ANSSI for information security (National Cybersecurity Agency of
France) [@anssi_site].

2- FAIR data (i.e., Findable, Accessible, Interoperable, and Reusable): This module
focuses on organizing and sharing data according to open science principles
[@Wilkinson:2016]. It introduces the students and new team members examples of good
practices and raises awareness of these important issues.
3- UNIX command-line: This module provides participants with a quick introduction
to the basic commands needed to navigate and to manipulate files on servers
present on the installed systems (e.g., for example infrastructures running on
Debian)
4- Digital sobriety: efficient and sustainable computing. Computing consumes a
significant amount of energy, whether through the code we write, our email
usage, or the use of conversational agents like ChatGPT. This module raises
awareness of digital sobriety and responsible computing.

Each module combines brief conceptual lessons with multiple choice questions (MCQ) that allow immediate application to participants’ own workflows. These modules promote responsible, efficient, and reproducible computing practices suitable across disciplines and career stages. To increase accessibility and reuse, all modules are developed in both French and English. Adding a module or question is made easy by editing a CSV file. SysTox-READY is freely available at: http://systox-ready.u-paris-sciences.fr

# Statement of need
Many academic researchers, including students, postdoctoral researchers, and early- career scientists, rely on shared computing infrastructures for their work, yet often lack basic skills to use these resources safely, efficiently, and responsibly. Without proper training, users may inadvertently compromise data security, violate FAIR data principles, or create inefficient workflows that hinder reproducibility and collaboration. SysTox-READY addresses this gap by providing targeted, hands-on training that prepares users to navigate shared servers, adopt good computational practices, and integrate sustainability principles in their research. The module is suitable for a broad audience of researchers at any career stage who plan to access institutional servers and wish to work effectively while respecting community standards.

# Learning Objectives
By the end of the training, participants will be able to:
1- Apply basic cybersecurity practices to protect data and shared resources.
2- Implement FAIR principles for research data management.
3- Use fundamental UNIX commands to navigate and manipulate files on shared
servers.
4- Integrate principles of digital sobriety to optimize computational and
environmental efficiency.
5- Organize research workflows effectively to foster reproducibility and
collaboration.

# Authors’ story and expertise
The SysTox group develops computational tools for toxicology research [@Jaylet:2025 ; @Gou:2025 ; @Crouzet:2023 ; @systox], and has firsthand experience mentoring students and scientists in shared computing environments. SysTox-READY emerged from the team’s recognition that foundational training is critical before granting server access, and that modular, bilingual resources improve accessibility and adoption across diverse audiences. By the end of the course, participants gain practical skills to work safely, efficiently, and responsibly on shared research infrastructures, fostering reproducible and sustainable research practices.

# Instructional Design and Experience
- Modular Structure: The program is divided into four independent modules, allowing flexibility based on participants’ prior experience. These modules are easy to modify. 
- Hands-On Learning: Each module combines short conceptual lessons with MCQ on live servers.
- Bilingual Access: All modules are available in French and English, ensuring inclusivity and wider dissemination.
- Focus on Good Practices: Practical exercises emphasize “good enough practices” that are broadly applicable, promoting autonomy, reproducibility, and responsible use of shared infrastructure.
- A certificate of completion has also been created, allowing each participant to keep an official record of their participation in the module.

# Materials
The website is developed using the Python Streamlit package[@streamlit]. A CSV file containing the different text sections, questions, and associated answers is managed with Pandas[@pandas:2020]. Each row includes a language tag and a topic tag, allowing for easy translation of each element. A regular expression is used to extract the rows corresponding to the desired tags, making it straightforward to add new questions or even an entire module. A copy of the certificate is saved on our server for record- keeping. The website code is released under the CeCILL-2.1 license (compatible with OSI-approved licenses). The slides for the modules are published under a CC-BY license. All training materials are open source, hosted on GitHub https://github.com/systox1124/systox-ready , and intended for reuse and adaptation by the community.

# Acknowledgements UPC, Inserm
The authors would like to express their sincere gratitude to all colleagues and collaborators from the INSERM SysTox team who contributed to this study :Q. Capdet, A. Devouge, A. Dubois, A. Girardon, M. Gou, T. Jaylet, P. Jeannin, S. Jeannin, E. Juillet, M. Kim. We also want to thank the IT service of UFR biomed and J. Fumey for their help.  We thank the Université Paris Cité, France, for providing the facilities and resources necessary to carry out this project.
