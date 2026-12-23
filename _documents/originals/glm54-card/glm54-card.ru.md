---
kind: translation
source_id: glm54-card
source_card: _sources/glm54-card.md
title: "GLM-5.4"
original_title: "GLM-5.4"
date: '2026-12-01'
added: '2026-12-23'
languages: [en, ru]
translation_scope: full
original_path: _documents/originals/glm54-card/glm54-card.original.md
original_sha256: 742991c7ed7746350dfafe1d0ef1d8ed76559ef8db1b2e36703d0883f8f6535e
sources:
  - https://huggingface.co/zai-org/GLM-5.4
tags: [source, models, weights]
translator: claude
---

# GLM-5.4

[Оригинал](glm54-card.original.md) · [Источник](../../../_sources/glm54-card.md)

> Примечание переводчика: переведена карточка модели целиком. Она просит ссылаться на технический отчёт, но ссылка ведёт на отчёт прежней GLM-5.

👋 Присоединяйтесь к нашему сообществу в [WeChat](https://raw.githubusercontent.com/zai-org/GLM-5/refs/heads/main/resources/wechat.png) или [Discord](https://discord.gg/QR7SARHRxK).

📖 Прочитайте [блог](https://z.ai/blog/glm-5.4) о GLM-5.4 и [технический отчёт](https://arxiv.org/abs/2602.15763) о GLM-5.

📍 API-сервисы GLM-5.4 доступны на [платформе Z.ai API](https://docs.z.ai/guides/llm/GLM-5.4).

## Введение

GLM-5.4 — наша первая флагманская модель на архитектуре Loop Transformer, трансформера с петлёй. По уровню интеллекта она сопоставима с моделями на 2–3 трлн параметров.

С GLM-5.4 начинается **обобщённый кодинг (Generalized Coding)**: код становится основой для решения гораздо более широкого круга задач и открывает новые возможности.

### Архитектура с петлёй

![Архитектура GLM-5.4](../../../_media/glm54/glm54-loop.png)

## Локальный запуск GLM-5.4

GLM-5.4 можно развернуть с помощью следующих фреймворков. Попробуйте любой из них:

- [SGLang](https://github.com/sgl-project/sglang) — см. [сборник рецептов](https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4)
- [vLLM](https://github.com/vllm-project/vllm) — см. [рецепты](https://recipes.vllm.ai/zai-org/GLM-5.4)
- [TokenSpeed](https://github.com/lightseekorg/tokenspeed) — см. [здесь](https://lightseek.org/tokenspeed/recipes/models#glm-5-4)
- [Transformers](https://github.com/huggingface/transformers) — см. [документацию transformers](https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md)

## Цитирование

Если GLM-5.4 пригодилась вам в исследовании, пожалуйста, сошлитесь на наш технический отчёт:

```bibtex
@misc{glm5team2026glm5vibecodingagentic,
      title={GLM-5: from Vibe Coding to Agentic Engineering},
      author={GLM-5-Team and : and Aohan Zeng and Xin Lv and Zhenyu Hou and Zhengxiao Du and Qinkai Zheng and Bin Chen and Da Yin and Chendi Ge and Chenghua Huang and Chengxing Xie and Chenzheng Zhu and Congfeng Yin and Cunxiang Wang and Gengzheng Pan and Hao Zeng and Haoke Zhang and Haoran Wang and Huilong Chen and Jiajie Zhang and Jian Jiao and Jiaqi Guo and Jingsen Wang and Jingzhao Du and Jinzhu Wu and Kedong Wang and Lei Li and Lin Fan and Lucen Zhong and Mingdao Liu and Mingming Zhao and Pengfan Du and Qian Dong and Rui Lu and Shuang-Li and Shulin Cao and Song Liu and Ting Jiang and Xiaodong Chen and Xiaohan Zhang and Xuancheng Huang and Xuezhen Dong and Yabo Xu and Yao Wei and Yifan An and Yilin Niu and Yitong Zhu and Yuanhao Wen and Yukuo Cen and Yushi Bai and Zhongpei Qiao and Zihan Wang and Zikang Wang and Zilin Zhu and Ziqiang Liu and Zixuan Li and Bojie Wang and Bosi Wen and Can Huang and Changpeng Cai and Chao Yu and Chen Li and Chengwei Hu and Chenhui Zhang and Dan Zhang and Daoyan Lin and Dayong Yang and Di Wang and Ding Ai and Erle Zhu and Fangzhou Yi and Feiyu Chen and Guohong Wen and Hailong Sun and Haisha Zhao and Haiyi Hu and Hanchen Zhang and Hanrui Liu and Hanyu Zhang and Hao Peng and Hao Tai and Haobo Zhang and He Liu and Hongwei Wang and Hongxi Yan and Hongyu Ge and Huan Liu and Huanpeng Chu and Jia'ni Zhao and Jiachen Wang and Jiajing Zhao and Jiamin Ren and Jiapeng Wang and Jiaxin Zhang and Jiayi Gui and Jiayue Zhao and Jijie Li and Jing An and Jing Li and Jingwei Yuan and Jinhua Du and Jinxin Liu and Junkai Zhi and Junwen Duan and Kaiyue Zhou and Kangjian Wei and Ke Wang and Keyun Luo and Laiqiang Zhang and Leigang Sha and Liang Xu and Lindong Wu and Lintao Ding and Lu Chen and Minghao Li and Nianyi Lin and Pan Ta and Qiang Zou and Rongjun Song and Ruiqi Yang and Shangqing Tu and Shangtong Yang and Shaoxiang Wu and Shengyan Zhang and Shijie Li and Shuang Li and Shuyi Fan and Wei Qin and Wei Tian and Weining Zhang and Wenbo Yu and Wenjie Liang and Xiang Kuang and Xiangmeng Cheng and Xiangyang Li and Xiaoquan Yan and Xiaowei Hu and Xiaoying Ling and Xing Fan and Xingye Xia and Xinyuan Zhang and Xinze Zhang and Xirui Pan and Xu Zou and Xunkai Zhang and Yadi Liu and Yandong Wu and Yanfu Li and Yidong Wang and Yifan Zhu and Yijun Tan and Yilin Zhou and Yiming Pan and Ying Zhang and Yinpei Su and Yipeng Geng and Yong Yan and Yonglin Tan and Yuean Bi and Yuhan Shen and Yuhao Yang and Yujiang Li and Yunan Liu and Yunqing Wang and Yuntao Li and Yurong Wu and Yutao Zhang and Yuxi Duan and Yuxuan Zhang and Zezhen Liu and Zhengtao Jiang and Zhenhe Yan and Zheyu Zhang and Zhixiang Wei and Zhuo Chen and Zhuoer Feng and Zijun Yao and Ziwei Chai and Ziyuan Wang and Zuzhou Zhang and Bin Xu and Minlie Huang and Hongning Wang and Juanzi Li and Yuxiao Dong and Jie Tang},
      year={2026},
      eprint={2602.15763},
      archivePrefix={arXiv},
      primaryClass={cs.LG},
      url={https://arxiv.org/abs/2602.15763},
}
```
