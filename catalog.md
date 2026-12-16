# Neural Reality Inspires

## Animal circuits and emulation

Connectomes specify who connects to whom. Neural recordings constrain how activity changes in a living circuit. Models can combine both kinds of evidence and test a prediction by comparing it with behavior or neural activity after an intervention.

Whole-brain coverage is a statement about scope. Emulation fidelity depends on what the model reproduces, including cell dynamics, behavioral state and sensorimotor feedback. Fly models and the MICrONS mouse cortical volume offer different scales and kinds of validation.

### Connectome-constrained fly simulations

- [A Drosophila computational brain model reveals sensorimotor processing](https://pubmed.ncbi.nlm.nih.gov/39358519/) · Philip K. Shiu et al. · Nature · 2024 · Abstract only. A whole-brain spiking model built from connectivity and inferred neurotransmitter identities predicted feeding and grooming circuit responses, with selected feeding predictions validated through optogenetic and behavioral experiments.
- [Connectome-constrained networks predict neural activity across the fly visual system](https://pubmed.ncbi.nlm.nih.gov/39261740/) · Janne K. Lappalainen et al. · Nature · 2024 · Abstract only. A network constrained by the connectivity of 64 fly visual cell types and optimized for motion detection predicted neural responses consistent with experimental measurements across 26 studies.

### FlyWire

- [Neuronal wiring diagram of an adult brain](https://pmc.ncbi.nlm.nih.gov/articles/PMC11446842/) · Sven Dorkenwald et al. · Nature · 2024 · Full text. The FlyWire collaboration reconstructed 139,255 neurons and approximately 54.5 million chemical synapses in the brain of a single adult female fruit fly.

### MICrONS

- [Functional connectomics reveals general wiring rule in mouse visual cortex](https://pubmed.ncbi.nlm.nih.gov/40205211/) · Zhuokun Ding et al. · Nature · 2025 · Abstract only. MICrONS data showed preferential connectivity between neurons with similar functional responses across cortical layers and areas, with shared feature tuning predicting fine-scale connectivity beyond anatomical proximity.
- [Functional connectomics spanning multiple areas of mouse visual cortex](https://pubmed.ncbi.nlm.nih.gov/40205214/) · MICrONS Consortium et al. · Nature · 2025 · Abstract only. MICrONS co-registered calcium recordings from approximately 75,000 neurons across four visual cortical areas in an awake mouse with an electron microscopy reconstruction containing more than 200,000 cells and approximately 500 million synapses.

### Whole-brain emulation

- [How the Eon Team Produced a Virtual Embodied Fly](https://eon.systems/updates/embodied-brain-emulation) · Scott Harris et al. · Eon Systems technical report · 2026 · Full text. A connectome-derived fly brain model coupled to a simulated body demonstrated food seeking, grooming and feeding through partly hand-designed controllers, with biological validation of its internal dynamics still outstanding.

## Brain encoding and foundation models

Encoding predicts a measured neural response from a stimulus. Foundation models learn from many recordings or tasks and can be adapted to a new subject, task or measurement. TRIBE v2 represents a stimulus-to-response route. Brain-JEPA learns directly from fMRI time series. Meta’s Universal Brain Model learns from five recording modalities and supplies representations for downstream tasks, including the Brain Perception Decoder.

Cross-subject results depend on the amount of calibration and on which people, scanners and stimuli were held out. Cross-species tests require a defined correspondence between signals, cell types, areas or tasks.

### Brain Dynamics Foundation Models

- [Universal Brain Model: a unified architecture to scale with human brain activity](https://github.com/facebookresearch/universal-brain/blob/main/paper/universal_brain_model.pdf) · Hubert Banville et al. · Meta FAIR manuscript · 2026 · Abstract only. The authors trained one architecture across EEG, MEG, iEEG, fMRI and fNIRS and report top-three performance on 73% of evaluated task–device pairs in NeuralBench.
- [Brain-JEPA: Brain Dynamics Foundation Model with Gradient Positioning and Spatiotemporal Masking](https://proceedings.neurips.cc/paper_files/paper/2024/hash/9c3828adf1500f5de3c56f6550dfe43c-Abstract-Conference.html) · Zijian Dong et al. · NeurIPS 2024 · 2024 · Abstract only. Brain-JEPA combines functional brain gradients with spatiotemporal masking to learn transferable fMRI representations that improve demographic, clinical and individual-trait prediction.

### Cross-Subject Decoding

- [MindEye2: Shared-Subject Models Enable fMRI-To-Image With 1 Hour of Data](https://proceedings.mlr.press/v235/scotti24a.html) · Paul S. Scotti et al. · ICML 2024 · 2024 · Full text. Pretraining a shared visual decoding model across participants enabled reconstruction of viewed images after adaptation with approximately one hour of fMRI data from a new participant.

### Cross-species decoding

- [Somatotopic functional connectivity gradients in the monkey and human striatum](https://pubmed.ncbi.nlm.nih.gov/42948243/) · Naokazu Goda et al. · Imaging Neuroscience · 2026 · Abstract only. A cross-species decoder using an anatomically aligned macaque somatotopic map accurately predicted the organization of body-part representations in the human posterior putamen.
- [Translating functional brain activity between humans and monkeys](https://pubmed.ncbi.nlm.nih.gov/42856378/) · K. Braunlich et al. · bioRxiv preprint · 2026 · Abstract only. Spatiotemporal alignment and between-species decoding of human and macaque fMRI revealed a broadly conserved visual hierarchy alongside stimulus-dependent differences in higher-order cortical correspondence.

### Cross-species encoding

- [A foundation model of visual brain activity across modalities and species](https://arxiv.org/abs/2612.24909) · Dongyang Li et al. · arXiv preprint · 2026 · Abstract only. NeuroPlato predicted neuronal responses in two held-out macaques using human neural recordings, electrode descriptors and unlabelled target responses without fitting a separate readout to either target animal.

### Multimodal Brain Response Prediction

- [A foundation model of vision, audition, and language for in-silico neuroscience](https://ai.meta.com/research/publications/a-foundation-model-of-vision-audition-and-language-for-in-silico-neuroscience/) · Stéphane d'Ascoli et al. · arXiv / Meta AI Research · 2026 · Abstract only. TRIBE v2, trained using over 1,000 hours of fMRI from 720 participants, predicts human brain responses to previously unseen audiovisual and linguistic stimuli, tasks and participants more accurately than conventional linear encoding models.

## Representational convergence

Brains and artificial networks can be compared by asking whether the same images, words or time windows occupy similar positions in their representations. Studies compare local neighbors, global geometry, predictable components and transferable dimensions.

A convergence result depends on the stimulus set, layer, comparison metric and baseline. The Platonic Brain illustrates why local and global measures can tell different stories for the same recordings. Its movie-viewing dataset contains six participants. Local EEG alignment with video and language models was only modestly above time-shifted controls, and the study leaves the effect of scale open.

### Biological–Artificial Representational Convergence

- [Privileged representational axes in biological and artificial neural networks](https://www.nature.com/articles/s41562-026-02515-3) · Meenakshi Khosla et al. · Nature Human Behaviour · 2026 · Abstract only. Native representational axes exhibited systematic alignment across biological sensory systems and trained artificial networks, enabling axis-sensitive similarity measures to distinguish competing models of sensory processing.

### Brain–Language Model Convergence

- [Brain–Language Model Alignment: Insights into the Platonic Hypothesis and Intermediate-Layer Advantage](https://proceedings.mlr.press/v322/lopez-cardona26a.html) · Angela Lopez-Cardona et al. · UniReps, PMLR 322 · 2026 · Full text. A review of 25 fMRI studies found recurring evidence for shared abstract structure between brains and language models and for stronger neural alignment in intermediate model layers.
- [Shared computational principles for language processing in humans and deep language models](https://www.nature.com/articles/s41593-022-01026-4) · Ariel Goldstein et al. · Nature Neuroscience · 2022 · Abstract only. Human intracranial recordings during narrative listening and autoregressive language models exhibited corresponding signatures of next-word prediction, post-onset surprise and context-dependent word representation.

### Cross-Species Representational Convergence

- [Shared and Distinct High-Dimensional Object Spaces in Human and Macaque Inferotemporal Cortex](https://www.biorxiv.org/content/10.64898/2026.05.20.724014v2.full) · Sander van Bree and Martin N. Hebart · bioRxiv preprint · 2026 · Abstract only. Aligning human fMRI and macaque multi-unit responses to 8,640 object images revealed shared high-dimensional visual and conceptual representations alongside species-specific differences.

### Cross-Subject Representational Convergence

- [Platonic Representations in the Human Brain: Unsupervised Recovery of Universal Geometry](https://arxiv.org/abs/2605.20496) · Pablo Marcos-Manchón, Rishi Jha and Lluís Fuentemilla · arXiv preprint · 2026 · Abstract only. Independently learned visual fMRI embeddings could be aligned across individuals through unsupervised rotations without paired cross-subject samples, with a shared coordinate system further improving retrieval.

### EEG Representational Convergence

- [The Platonic Brain: Representational Convergence in EEG Foundation Models](https://arxiv.org/abs/2611.05097) · Nicolas Waehner et al. · arXiv preprint · 2026 · Full text. Across 14 EEG models and six participants, better EEG-marker decoding tracked stronger agreement among model families and stronger global alignment with language representations. Vision and local cross-modal alignment varied with the metric.

### Representational Convergence

- [Position: The Platonic Representation Hypothesis](https://proceedings.mlr.press/v235/huh24a.html) · Minyoung Huh et al. · ICML 2024 · 2024 · Full text. The authors observed increasing agreement between representations learned by higher-performing vision and language models and proposed that this trend reflects convergence toward a shared statistical representation of reality.

### Representational Convergence — Measurement and Counterevidence

- [Back into Plato's Cave: Examining Cross-modal Representational Convergence at Scale](https://arxiv.org/abs/2604.18572) · A. Sophia Koepke et al. · arXiv preprint · 2026 · Abstract only. Image–text neighbourhood agreement required increasingly large neighbourhoods as evaluation datasets grew, and the apparent alignment advantage of stronger language models saturated among recent models.
- [Revisiting the Platonic Representation Hypothesis: An Aristotelian View](https://proceedings.mlr.press/v306/groger26a.html) · Fabian Gröger, Shuo Wen and Maria Brbic · ICML 2026 · 2026 · Full text. After calibrating similarity metrics for network scale, apparent global spectral convergence largely disappeared while significant agreement in local neighbourhood relationships remained.

### Universal Object Representations

- [Characterizing universal object representations across vision models](https://arxiv.org/abs/2605.13675) · Florian P. Mahner et al. · arXiv preprint · 2026 · Abstract only. Across 162 vision models, frequently recurring object dimensions were more interpretable and conceptually driven, and models containing more universal dimensions better predicted macaque inferotemporal activity and human similarity judgments.

### Universal Visual Representations

- [Universal dimensions of visual representation](https://pubmed.ncbi.nlm.nih.gov/40601729/) · Zirui Chen and Michael F. Bonner · Science Advances · 2025 · Abstract only. Visual features that recur across networks trained with different architectures, objectives and datasets preferentially predict human visual cortical responses measured with fMRI.

## Large-to-small model transfer

Distillation transfers behavior during training. Stitching connects part of one network to part of another. Activation and KV-cache handoffs reuse prompt computation at inference time. Learned translators address differences in layers, channel dimensions and tokenization.

Compare the same task against native receiver performance, standalone sender performance and a text-mediated handoff when available. A result near the receiver baseline can establish efficient reuse while leaving the sender’s advantage unmeasured.

### Cross-model translators

- [Prefill-Free Cross-Family KV Cache Transfer for Heterogeneous Multi-Agent LLMs](https://arxiv.org/abs/2609.32259) · Vincent-Daniel Yun et al. · arXiv · 2026 · Abstract only. HeteroFold translated caches between frozen models with different tokenizers and architectures, achieving a 10.7-fold speedup over native receiver prefill for Llama-3.1-8B to Ministral-3-14B transfer at 32K context length.
- [When Does Latent Communication Pay? A Causal Audit of Relayed KV Caches in Multi-Agent LLMs](https://arxiv.org/abs/2608.04893) · Jiaming Cheng, Subhransu Das and Rajiv Ramnath · arXiv · 2026 · Abstract only. Controlled cache substitutions showed that substantial performance gains can persist when receivers obtain another example's cache, demonstrating that benchmark improvements alone cannot establish example-specific information transfer.
- [Harnessing the Universal Geometry of Embeddings](https://arxiv.org/abs/2505.12540) · Rishi Jha, Collin Zhang, Vitaly Shmatikov and John X. Morris · arXiv · 2025 · Abstract only. The vec2vec method learned to translate text embeddings between independently trained encoders without paired examples or encoder access, achieving high cosine similarity across heterogeneous model pairs.
- [Latent Space Translation via Inverse Relative Projection](https://arxiv.org/abs/2406.15057) · Valentino Maiorca et al. · arXiv · 2024 · Abstract only. Using an invertible relative representation as an intermediary enabled direct translation between independently trained latent spaces and zero-shot stitching of pretrained encoders and classifiers across modalities.

### Distillation

- [Distilling Step-by-Step! Outperforming Larger Language Models with Less Training Data and Smaller Model Sizes](https://aclanthology.org/2023.findings-acl.507/) · Cheng-Yu Hsieh et al. · Findings of ACL 2023 · 2023 · Abstract only. Using teacher-generated rationales as additional supervision enabled a 770-million-parameter T5 student trained on 80% of the ANLI dataset to outperform a few-shot 540-billion-parameter PaLM teacher.
- [TinyBERT: Distilling BERT for Natural Language Understanding](https://aclanthology.org/2020.findings-emnlp.372/) · Xiaoqi Jiao et al. · Findings of EMNLP 2020 · 2020 · Abstract only. Distillation during both pretraining and task-specific learning produced a four-layer student retaining more than 96.8% of BERT-Base's GLUE performance with a 7.5-fold reduction in model size and 9.4-fold faster inference.
- [Patient Knowledge Distillation for BERT Model Compression](https://aclanthology.org/D19-1441/) · Siqi Sun et al. · EMNLP-IJCNLP 2019 · 2019 · Abstract only. Training shallow BERT students to imitate multiple intermediate teacher layers improved performance across several language tasks while increasing training efficiency.

### Large-to-small activation handoff

- [Latent Bridge: Asking for Help Without Words](https://arxiv.org/abs/2611.21301) · Qichao Wang et al. · arXiv · 2026 · Full text. A learned bridge converting large-model prefill activations into additional attention keys and values raised Qwen3.5-4B's macro-average across five mathematics and coding benchmarks from 63.94% to 66.74% with GLM-5.3 and 66.20% with DeepSeek-V4-Flash, while Qwen generated every output token.

### Large-to-small prefill handoff

- [A Universal Context-Reuse Layer for Cross-Model KV Sharing](https://arxiv.org/abs/2608.30963) · Yi Li et al. · arXiv · 2026 · Abstract only. Translating Llama-3.1-70B's cache for Qwen2.5-7B achieved 44.0% accuracy against native Qwen's 45.7% while reducing measured latency from 899 to 138 milliseconds.
- [BridgeKV: Large-Model Prefill and Small-Model Decoding for LLM Inference via KV Cache Translation](https://arxiv.org/abs/2611.11761) · Payman Behnam et al. · arXiv · 2026 · Abstract only. Translating a larger model's prompt cache for a smaller decoder from the same family outperformed matched fine-tuned small-model baselines in all 30 evaluated settings and closed up to 80% of the quality gap to the larger model.

### Model stitching

- [Revisiting Model Stitching In the Foundation Model Era](https://arxiv.org/abs/2603.12433) · Zheda Mai et al. · arXiv · 2026 · Abstract only. Matching features at the target network's penultimate layer improved stitching across heterogeneous vision foundation models, with some deeply stitched combinations outperforming both constituent models.
- [Transferring Linear Features Across Language Models With Model Stitching](https://arxiv.org/abs/2506.06609) · Alan Chen et al. · arXiv · 2025 · Abstract only. Affine mappings between language-model residual streams transferred probes and steering vectors across models and enabled up to 50% cheaper sparse-autoencoder training through small-to-large initialization.
- [Revisiting Model Stitching to Compare Neural Representations](https://proceedings.neurips.cc/paper_files/paper/2021/hash/01ded4259d101feb739b06c399e9cd9c-Abstract.html) · Yamini Bansal, Preetum Nakkiran and Boaz Barak · NeurIPS 2021 · 2021 · Abstract only. A simple trainable connector allowed independently trained supervised and self-supervised networks of the same architecture to exchange intermediate representations with negligible performance loss.

## Reading human neural activity

Decoding estimates a stimulus, action or state from neural activity. fMRI measures an indirect blood-oxygen signal. EEG and MEG capture fast aggregate dynamics. Implanted arrays measure more local signals and can support continuous control.

Read outputs in the context of their experiments. Image generators supply visual priors, semantic decoders recover gist, sleep-onset studies classify reported content, and clinical command-following tests look for responses to specific tasks. fMRI, EEG and MEG are noninvasive. Surface and penetrating intracranial electrodes are invasive and are studied under specific clinical research protocols.

### Attempted speech

- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](https://pubmed.ncbi.nlm.nih.gov/39141853/) · Nicholas S. Card et al. · New England Journal of Medicine · 2024 · Abstract only. A participant with ALS achieved 99.6% accuracy on a 50-word attempted-speech vocabulary after 30 minutes of cortical calibration recordings on the first day of use.
- [A high-performance neuroprosthesis for speech decoding and avatar control](https://pubmed.ncbi.nlm.nih.gov/37612505/) · Sean L. Metzger et al. · Nature · 2023 · Abstract only. Cortical recordings from a participant with severe paralysis enabled real-time decoding of attempted speech into text, synthesized audio and facial-avatar movements.
- [A high-performance speech neuroprosthesis](https://pubmed.ncbi.nlm.nih.gov/37612500/) · Francis R. Willett et al. · Nature · 2023 · Abstract only. An intracortical speech interface decoded one participant's attempted speech at 62 words per minute with a 23.8% word error rate using a 125,000-word vocabulary.

### Attention

- [Decoding and Reconstructing the Focus of Spatial Attention from the Topography of Alpha-band Oscillations](https://pubmed.ncbi.nlm.nih.gov/27003790/) · Jason Samaha et al. · Journal of Cognitive Neuroscience · 2016 · Abstract only. The spatial distribution of EEG alpha power enabled reconstruction of covertly attended locations beginning approximately 450 milliseconds after an attention cue.

### Auditory attention

- [Selective cortical representation of attended speaker in multi-talker speech perception](https://pubmed.ncbi.nlm.nih.gov/22522927/) · Nima Mesgarani and Edward F. Chang · Nature · 2012 · Abstract only. Auditory cortical recordings during competing speech revealed selective representations of the attended speaker that supported decoding of attended words and speaker identity.

### Body schema

- [Spatiotemporal brain dynamics of limb ownership perception](https://www.nature.com/articles/s41467-026-79003-9) · Maximilian F. A. Hauser et al. · Nature Communications · 2026 · Abstract only. Multivariate MEG analysis during the rubber hand illusion identified successive neural patterns associated with bodily expectations, multisensory integration and limb ownership.
- [Direction decoding of imagined hand movements using subject-specific features from parietal EEG](https://pubmed.ncbi.nlm.nih.gov/35901779/) · Gangadharan K. Sagila et al. · Journal of Neural Engineering · 2022 · Abstract only. Participant-specific parietal EEG features distinguished imagined leftward and rightward hand movements with an average accuracy of 73.33% across 15 healthy participants.
- [Tool-use induces morphological updating of the body schema](https://www.sciencedirect.com/science/article/pii/S0960982209011099) · Lucilla Cardinali et al. · Current Biology · 2009 · Abstract only. After using an arm-extending mechanical grabber, participants showed changes in subsequent free-hand movement kinematics consistent with an updated representation of arm length.

### Cognitive workload

- [Estimating workload using EEG spectral power and ERPs in the n-back task](https://pubmed.ncbi.nlm.nih.gov/22832068/) · Anne-Marie Brouwer et al. · Journal of Neural Engineering · 2012 · Abstract only. EEG spectral and event-related measures distinguished the highest and lowest n-back workload conditions with approximately 80–90% accuracy using two-minute observation periods.

### Consciousness detection

- [Detection of Brain Activation in Unresponsive Patients with Acute Brain Injury](https://pubmed.ncbi.nlm.nih.gov/31242361/) · Jan Claassen et al. · New England Journal of Medicine · 2019 · Abstract only. EEG analysis detected command-related brain activation in 15% of behaviorally unresponsive patients with acute brain injury in the studied cohort.

### Dreams

- [Neural decoding of visual imagery during sleep](https://pubmed.ncbi.nlm.nih.gov/23558170/) · Tomoyasu Horikawa et al. · Science · 2013 · Abstract only. Decoders trained on waking visual perception identified object categories associated with verbal reports of visual imagery during sleep onset.

### Emotion

- [Discrete Neural Signatures of Basic Emotions](https://pubmed.ncbi.nlm.nih.gov/25924952/) · Heini Saarimäki et al. · Cerebral Cortex · 2016 · Abstract only. Multivariate fMRI classifiers distinguished six experimentally induced emotions and generalized across movie-based and mental-imagery induction methods.

### Handwriting

- [High-performance brain-to-text communication via handwriting](https://pubmed.ncbi.nlm.nih.gov/33981047/) · Francis R. Willett et al. · Nature · 2021 · Abstract only. A participant with paralysis produced text through attempted handwriting at 90 characters per minute with 94.1% raw online accuracy.

### Intention

- [Telepathy](https://neuralink.com/trials/device-control/) · Neuralink · Sponsor trial page (accessed 2026) · 2026 · Abstract only. Investigational trials evaluate safety and digital-device control using an implanted motor cortex interface.
- [Walking naturally after spinal cord injury using a brain–spine interface](https://pubmed.ncbi.nlm.nih.gov/37225984/) · Henri Lorach et al. · Nature · 2023 · Abstract only. An implanted interface translated cortical movement intentions into spinal stimulation that enabled one participant with spinal cord injury to stand, walk and climb stairs.
- [Decoding motor imagery from the posterior parietal cortex of a tetraplegic human](https://pubmed.ncbi.nlm.nih.gov/25999506/) · Tyson Aflalo et al. · Science · 2015 · Abstract only. Posterior parietal recordings from a participant with tetraplegia enabled decoding of imagined movement goals, trajectories and movement types.

### Internal speech

- [Inner speech in motor cortex and implications for speech neuroprostheses](https://pubmed.ncbi.nlm.nih.gov/40816265/) · Erin M. Kunz et al. · Cell · 2025 · Full text. Intracortical recordings revealed shared and distinguishable representations of attempted and inner speech, enabling partial decoding during instructed tasks and demonstrating strategies to prevent unintended decoding.

### Interpersonal neural coupling

- [Speaker–listener neural coupling underlies successful communication](https://pubmed.ncbi.nlm.nih.gov/20660768/) · Greg J. Stephens, Lauren J. Silbert and Uri Hasson · Proceedings of the National Academy of Sciences · 2010 · Abstract only. Speaker and listener fMRI responses became temporally coupled during storytelling, and stronger anticipatory listener responses were associated with better comprehension.

### Language

- [Mind captioning: Evolving descriptive text of mental content from human brain activity](https://pubmed.ncbi.nlm.nih.gov/41191769/) · Tomoyasu Horikawa · Science Advances · 2025 · Full text. A method combining decoded semantic features with iterative text generation produced descriptions of viewed and recalled video content, including information about relationships between objects and actions.
- [Decoding speech perception from non-invasive brain recordings](https://www.nature.com/articles/s42256-023-00714-5) · Alexandre Défossez et al. · Nature Machine Intelligence · 2023 · Full text. A contrastively trained model identified corresponding speech segments from three seconds of MEG activity with accuracy reaching 41% in the reported retrieval task.
- [Semantic reconstruction of continuous language from non-invasive brain recordings](https://www.nature.com/articles/s41593-023-01304-9) · Jerry Tang, Amanda LeBel, Shailee Jain and Alexander G. Huth · Nature Neuroscience · 2023 · Abstract only. A participant-specific fMRI decoder recovered aspects of the meaning of heard speech, imagined speech and silent videos, with successful decoding dependent on participant cooperation.

### Memory

- [Internally generated reactivation of single neurons in human hippocampus during free recall](https://pubmed.ncbi.nlm.nih.gov/18772395/) · Hagar Gelbard-Sagiv et al. · Science · 2008 · Abstract only. Hippocampal and entorhinal neurons selectively responsive to particular video episodes reactivated before participants verbally recalled those episodes.

### Mind blanking

- [Mind blanking is a distinct mental state linked to a recurrent brain profile of globally positive connectivity during ongoing mentation](https://pubmed.ncbi.nlm.nih.gov/36194631/) · Sepehr Mortaheb et al. · Proceedings of the National Academy of Sciences · 2022 · Abstract only. Self-reported mind blanking during wakefulness was associated with a recurrent fMRI connectivity pattern characterized by broadly positive correlations across brain regions.

### Multimodal decoding

- [Brain Perception Decoder: Reconstructing Long-Form Videos, Sounds and Language from fMRI](https://github.com/facebookresearch/brain-perception-decoder/blob/main/paper/brain_perception_decoder.pdf) · Marlène Careil et al. · Meta FAIR manuscript · 2026 · Abstract only. Fine-tuning the Universal Brain Model let generative decoders recover aspects of the scene, voices and dialogue from up to 30 seconds of fMRI in four movie viewers.

### Music

- [Music can be reconstructed from human auditory cortex activity using nonlinear decoding models](https://pubmed.ncbi.nlm.nih.gov/37582062/) · Ludovic Bellier et al. · PLOS Biology · 2023 · Abstract only. Nonlinear decoding of intracranial recordings from 29 patients reconstructed recognizable acoustic features of a Pink Floyd song and identified cortical responses associated with musical rhythm.

### Pain

- [An fMRI-Based Neurologic Signature of Physical Pain](https://pubmed.ncbi.nlm.nih.gov/23574118/) · Tor D. Wager et al. · New England Journal of Medicine · 2013 · Abstract only. A distributed fMRI signature predicted experimentally induced heat pain in healthy participants and showed reduced responses following administration of an analgesic.

### Smell

- [Single-neuron representations of odours in the human brain](https://www.nature.com/articles/s41586-024-08016-5) · Marcel S. Kehl et al. · Nature · 2024 · Full text. Human single-neuron recordings distinguished chemical odor identity in piriform cortex from subjective odor perception in the hippocampus and revealed responses shared across odors and related images.

### Space

- [Decoding neuronal ensembles in the human hippocampus](https://pubmed.ncbi.nlm.nih.gov/19285400/) · Demis Hassabis et al. · Current Biology · 2009 · Abstract only. Multivariate analysis of hippocampal fMRI activity distinguished participants' locations within a virtual environment.

### Typing

- [Noninvasive decoding of typed sentences from human brain activity](https://pubmed.ncbi.nlm.nih.gov/42374156/) · Jarod Lévy et al. · Nature Neuroscience · 2026 · Full text. Brain2Qwerty decoded sentences during typing with average character error rates of 29% from MEG and 65% from EEG.

### Vision

- [Spurious reconstruction from brain activity](https://pubmed.ncbi.nlm.nih.gov/40499302/) · Ken Shirakawa et al. · Neural Networks · 2025 · Full text. Experiments showed that visually convincing diffusion reconstructions can arise from semantic classification and generative priors while failing to preserve stimulus-specific visual information.
- [Brain decoding: toward real-time reconstruction of visual perception](https://arxiv.org/abs/2310.19812) · Yohann Benchetrit, Hubert Banville and Jean-Rémi King · ICLR · 2024 · Full text. A MEG decoder recovered high-level visual features and improved image retrieval sevenfold relative to conventional linear decoders.
- [High-Resolution Image Reconstruction With Latent Diffusion Models From Human Brain Activity](https://openaccess.thecvf.com/content/CVPR2023/papers/Takagi_High-Resolution_Image_Reconstruction_With_Latent_Diffusion_Models_From_Human_Brain_CVPR_2023_paper.pdf) · Yu Takagi and Shinji Nishimoto · CVPR · 2023 · Full text. Mappings from fMRI activity to pretrained latent diffusion representations enabled reconstruction of viewed images with recognizable semantic and spatial features.
- [Reconstructing the Mind's Eye: fMRI-to-Image with Contrastive Learning and Diffusion Priors](https://proceedings.neurips.cc/paper_files/paper/2023/hash/4ddab70bf41ffe5d423840644d3357f4-Abstract-Conference.html) · Paul S. Scotti et al. · NeurIPS · 2023 · Full text. MindEye mapped visual fMRI recordings into pretrained image representations using complementary pathways for image retrieval and generative reconstruction.
- [Reconstructing visual illusory experiences from human brain activity](https://pmc.ncbi.nlm.nih.gov/articles/PMC10651116/) · Fan L. Cheng et al. · Science Advances · 2023 · Abstract only. A decoder trained on natural images reconstructed illusory contours and neon color spreading consistent with participants' perceptual experiences.
- [Reconstructing visual experiences from brain activity evoked by natural movies](https://pubmed.ncbi.nlm.nih.gov/21945275/) · Shinji Nishimoto et al. · Current Biology · 2011 · Abstract only. A Bayesian decoder combining visual cortical fMRI encoding models with a natural-movie prior reconstructed approximate moving scenes viewed by participants.

## Stimulation and feedback

Prostheses deliver sensory feedback through patterned stimulation. Adaptive stimulation changes treatment based on sensed signals. Neurofeedback changes a task’s reward based on decoded activity, and dream incubation uses cues around sleep onset.

Experimental success is measured by a specific outcome such as detecting a touch, recognizing a letter, changing a symptom or reporting a cued theme. Delivery methods, populations and evidence levels vary across studies.

### Adaptive DBS

- [Chronic adaptive deep brain stimulation versus conventional stimulation in Parkinson's disease: a blinded randomized feasibility trial](https://pubmed.ncbi.nlm.nih.gov/39160351/) · Carina R. Oehrn et al. · Nature Medicine · 2024 · Abstract only. A four-participant feasibility trial found that personalized adaptive stimulation reduced time spent experiencing troublesome Parkinson’s motor symptoms compared with optimized continuous stimulation.

### Auditory Prosthesis

- [Assessment of Speech Understanding After Cochlear Implantation in Adult Hearing Aid Users: A Nonrandomized Controlled Trial](https://jamanetwork.com/journals/jamaotolaryngology/fullarticle/2769938) · Craig A. Buchman et al. · JAMA Otolaryngology–Head & Neck Surgery · 2020 · Full text. Following cochlear implantation, 87 of 96 adult hearing-aid users achieved a clinically important improvement in word recognition in the implanted ear.

### Decoded Neurofeedback

- [Perceptual learning incepted by decoded fMRI neurofeedback without stimulus presentation](https://pubmed.ncbi.nlm.nih.gov/22158821/) · Kazuhisa Shibata et al. · Science · 2011 · Abstract only. Rewarding participants for reproducing early visual cortex activity associated with a particular orientation improved discrimination of that orientation without presenting the target stimulus during training.

### Dream Incubation

- [Targeted dream incubation at sleep onset increases post-sleep creative performance](https://pubmed.ncbi.nlm.nih.gov/37188795/) · Adam Haar Horowitz et al. · Scientific Reports · 2023 · Abstract only. Participants who incorporated an experimentally cued theme into sleep-onset dreams subsequently performed better on theme-related creativity tasks than participants experiencing sleep onset alone.

### Focused Ultrasound

- [Transcranial focused ultrasound modulates the activity of primary somatosensory cortex in humans](https://pubmed.ncbi.nlm.nih.gov/24413698/) · Wynn Legon et al. · Nature Neuroscience · 2014 · Abstract only. Focused ultrasound targeting human primary somatosensory cortex altered sensory-evoked electrical responses and improved sensory discrimination without measurable changes in attention or response bias.

### Memory Modulation

- [Closed-loop stimulation of temporal cortex rescues functional networks and improves memory](https://pubmed.ncbi.nlm.nih.gov/29410414/) · Youssef Ezzyat et al. · Nature Communications · 2018 · Abstract only. A system that detected poor memory-encoding states and stimulated lateral temporal cortex improved subsequent recall in participants undergoing intracranial monitoring.

### TMS

- [Induction of speech arrest and counting errors with rapid-rate transcranial magnetic stimulation](https://pubmed.ncbi.nlm.nih.gov/2027485/) · Alvaro Pascual-Leone et al. · Neurology · 1991 · Abstract only. Rapid-rate transcranial magnetic stimulation temporarily interrupted speech in six participants with epilepsy, with the affected hemisphere corresponding to independently established language dominance.

### Tactile Feedback

- [A brain-computer interface that evokes tactile sensations improves robotic arm control](https://pubmed.ncbi.nlm.nih.gov/34016775/) · Sharlene N. Flesher et al. · Science · 2021 · Abstract only. Intracortical stimulation providing artificial touch reduced a participant’s median robotic-arm task completion time from 20.9 to 10.2 seconds, primarily by accelerating grasping.

### Visual Prosthesis

- [Dynamic Stimulation of Visual Cortex Produces Form Vision in Sighted and Blind Humans](https://pubmed.ncbi.nlm.nih.gov/32413298/) · Michael S. Beauchamp et al. · Cell · 2020 · Abstract only. Sequential electrical stimulation tracing shapes across visual cortex enabled blind and sighted participants to recognize letter forms, with blind participants recognizing up to 86 forms per minute.

## Biological and neuromorphic computing

Living cultures and organoids can supply dynamics for a computational readout. Predictive models of organoid activity address a separate question about how those dynamics unfold. Neuromorphic chips implement event-driven computation in silicon.

Compare the task, training protocol, stability and baselines. Reservoir computing, forecasting neural activity and building programmable spiking hardware each call for different measures of progress.

### Biohybrid Intelligence

- [Brain organoid computing for robotic decision-making](https://pubmed.ncbi.nlm.nih.gov/42780126/) · Hongwei Cai et al. · bioRxiv (preprint) · 2026 · Abstract only. The Brainobot proof of concept integrated a brain organoid reservoir into a humanoid robot’s decision-making system for physical tasks including object grasping and laser chasing.

### Brain Organoids

- [A foundation model for brain organoid network dynamics uncovers intrinsic computation and convergent disease phenotypes](https://pubmed.ncbi.nlm.nih.gov/42999288/) · Hunter E. Schweiger et al. · bioRxiv (preprint) · 2026 · Abstract only. PULSE, a foundation model developed from over 900 hours of neural recordings, identified accelerated network maturation in held-out human 16p11.2-deletion organoids and altered coordination shared with SHANK3 deficiency.

### Cultured Neural Networks

- [In vitro neurons learn and exhibit sentience when embodied in a simulated game-world](https://pubmed.ncbi.nlm.nih.gov/36228614/) · Brett J. Kagan et al. · Neuron · 2022 · Abstract only. DishBrain cultures of human or rodent neurons exhibited rapid improvements in a simulated Pong task under structured closed-loop feedback, providing evidence of adaptive activity without independently establishing subjective experience.

### Living Neural Interfaces

- [Development of optically controlled "living electrodes" with long-projecting axon tracts for a synaptic brain-machine interface](https://pubmed.ncbi.nlm.nih.gov/33523957/) · Dayo O. Adewole et al. · Science Advances · 2021 · Abstract only. Engineered neuronal constructs supported optical stimulation and recording in vitro and demonstrated survival, integration and optical recording following implantation into rat cortex.

### Neuromorphic Computing

- [Rapid online learning and robust recall in a neuromorphic olfactory circuit](https://pubmed.ncbi.nlm.nih.gov/38650843/) · Nabil Imam and Thomas A. Cleland · Nature Machine Intelligence · 2020 · Abstract only. A digital neuromorphic circuit implemented on Intel Loihi learned odor representations from single examples and reliably identified learned odors despite substantial input interference.

### Organoid Intelligence

- [Goal-directed learning in cortical organoids](https://pubmed.ncbi.nlm.nih.gov/41720084/) · Ash Robbins et al. · Cell Reports · 2026 · Abstract only. Most mouse cortical organoids performed better on a simulated pole-balancing task with reinforcement-learning-selected feedback than with random or absent feedback, although improvements disappeared after a 45-minute rest.
- [Organoid intelligence (OI): the new frontier in biocomputing and intelligence-in-a-dish](https://www.frontiersin.org/journals/science/articles/10.3389/fsci.2023.1017235/full) · Lena Smirnova et al. · Frontiers in Science · 2023 · Full text. The authors defined organoid intelligence as a research program integrating brain organoids, electrophysiological interfaces, computational analysis and embedded ethics to investigate biological learning and information processing.

### Reservoir Computing

- [Brain organoid reservoir computing for artificial intelligence](https://www.nature.com/articles/s41928-023-01069-w) · Hongwei Cai et al. · Nature Electronics · 2023 · Abstract only. Brainoware used the nonlinear dynamics of a living brain organoid coupled to a high-density multielectrode array as a computational reservoir for limited speech recognition and nonlinear equation prediction.

### Wetware Computing

- [Open and remotely accessible Neuroplatform for research in wetware computing](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2024.1376042/full) · Fred D. Jordan et al. · Frontiers in Artificial Intelligence · 2024 · Full text. FinalSpark reported a remotely accessible electrophysiology platform used with more than 1,000 brain organoids over three years, generating over 18 terabytes of experimental data.

## Research groups

- [Yukiyasu Kamitani · Kamitani Lab](https://kamitani-lab.ist.i.kyoto-u.ac.jp/about/) · Visual decoding, imagery, and sleep-onset dream reports.
- [Tomoyasu Horikawa · NTT](https://www.kecl.ntt.co.jp/people/tomoyasu.horikawa.hp/) · Mind Captioning and semantic representations of perceived and recalled scenes.
- [Alexander Huth and Jerry Tang · HuthLab](https://huthlab.github.io/people.html) · Natural language encoding, semantic reconstruction, and mapping across participants.
- [Jean-Rémi King · Meta FAIR Brain & AI](https://kingjr.github.io/) · Brain foundation models and multimodal neural encoding and decoding.
- [Phillip Isola · MIT CSAIL](https://www.csail.mit.edu/person/phillip-john-isola) · Representation learning and the Platonic Representation Hypothesis.
- [Shinji Nishimoto and Yu Takagi · Visual reconstruction](https://nishimotolab.org/) · Visual brain encoding and image reconstruction, including the diffusion-decoding collaboration.
- [Frank Willett · Stanford](https://biox.stanford.edu/people/frank-willett) · Intracortical interfaces for handwriting, speech and inner speech.
- [Edward Chang · UCSF Chang Lab](https://changlab.ucsf.edu/) · Neural speech mechanisms, real-time decoding and avatar control.
- [Sergey Stavisky · UC Davis Neuroprosthetics Lab](https://health.ucdavis.edu/neurological-surgery/research/labs/) · Speech neuroprostheses and fast calibration for assistive communication.
- [Grégoire Courtine · EPFL](https://www.epfl.ch/labs/courtine-lab/) · Brain–spine interfaces and restoration of locomotion.
- [MICrONS Consortium](https://www.microns-explorer.org/) · Joint functional imaging and electron microscopy of mouse visual cortex.
- [Michael Bonner · Johns Hopkins](https://www.bonnerlab.org/) · How visual dimensions recur across neural networks and predict visual cortex.
- [Uri Hasson and Ariel Goldstein · Hasson Lab research](https://hassonlab.princeton.edu/people/ariel-goldstein) · Naturalistic language processing and comparisons between intracranial signals and language models.
- [Adam Haar Horowitz and Pattie Maes · MIT Media Lab](https://www.media.mit.edu/posts/mas-s63-engineering-sleep-and-dreams/) · Sleep-onset interaction, dream engineering and targeted dream incubation.
- [Mariya Toneva · NeuroAI](https://mtoneva.com/index.html) · Relationships between language-model representations and neural recordings, including brain-tuning.
