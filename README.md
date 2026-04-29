# SysTox-READY

## Authors

- Karine Audouze
- Theo Jamay
- the Systox Team
- Florence Jornod

Université Paris Cité, Inserm, HealthFex, 75006 Paris

## License

This project is distributed under the **CeCILL** free software license.

## Overview

**SysTox-READY** is a bilingual training platform designed to prepare students and scientists for the safe, efficient, and responsible use of shared research computing infrastructures. The training covers four core topics: **security**, **FAIR data**, **UNIX command line**, and **digital sobriety**. It is intended for users at different career stages and is available in both **English** and **French**.
**https://systox-ready.u-paris-sciences.fr**

## Local usage

To run **SysTox-READY** locally, you need a Python environment with the packages listed in `requirements.txt`.The training content is stored in a CSV file. Users can directly edit this file to modify existing questions, add new ones, update answers, or extend the training with additional modules and translations. This makes SysTox-READY easy to customize without changing the application code.

then run 
`python3 -m streamlit run systox-ready.py`
