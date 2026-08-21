"""Official ArXiv Category Taxonomy module.

Based on https://arxiv.org/category_taxonomy
"""

from typing import Optional

ARXIV_TAXONOMY = {
    # Computer Science
    "cs.AI": {
        "name": "Artificial Intelligence",
        "group": "Computer Science",
        "description": "Covers all areas of AI except Vision, Robotics, Machine Learning, Multiagent Systems, and Computation and Language.",
        "aliases": ["ai", "artificial intelligence", "expert systems", "knowledge representation", "planning"],
    },
    "cs.AR": {
        "name": "Hardware Architecture",
        "group": "Computer Science",
        "description": "Covers systems organization and hardware architecture.",
        "aliases": ["hardware", "architecture", "computer architecture"],
    },
    "cs.CC": {
        "name": "Computational Complexity",
        "group": "Computer Science",
        "description": "Covers models of computation, complexity classes, structural complexity, upper and lower bounds.",
        "aliases": ["complexity", "computational complexity"],
    },
    "cs.CE": {
        "name": "Computational Engineering, Finance, and Science",
        "group": "Computer Science",
        "description": "Covers applications of computer science to mathematical modeling of complex systems in science, engineering, and finance.",
        "aliases": ["computational science", "computational engineering"],
    },
    "cs.CG": {
        "name": "Computational Geometry",
        "group": "Computer Science",
        "description": "Covers algorithms and structures for geometric problems.",
        "aliases": ["geometry", "computational geometry"],
    },
    "cs.CL": {
        "name": "Computation and Language",
        "group": "Computer Science",
        "description": "Covers natural language processing, computational linguistics, speech, text retrieval, and language models.",
        "aliases": ["nlp", "natural language processing", "llm", "cl", "computation and language", "linguistics", "language models"],
    },
    "cs.CR": {
        "name": "Cryptography and Security",
        "group": "Computer Science",
        "description": "Covers cryptography, authentication, security protocols, public key systems, and privacy.",
        "aliases": ["security", "crypto", "cryptography", "privacy", "cybersecurity"],
    },
    "cs.CV": {
        "name": "Computer Vision and Pattern Recognition",
        "group": "Computer Science",
        "description": "Covers image processing, computer vision, pattern recognition, scene understanding, and video analysis.",
        "aliases": ["cv", "computer vision", "vision", "pattern recognition", "image processing"],
    },
    "cs.CY": {
        "name": "Computers and Society",
        "group": "Computer Science",
        "description": "Covers impact of computers on society, ethics, public policy, legal aspects, and education.",
        "aliases": ["society", "ethics", "ai ethics", "policy"],
    },
    "cs.DB": {
        "name": "Databases",
        "group": "Computer Science",
        "description": "Covers database management, data mining, and data processing.",
        "aliases": ["databases", "db", "data mining", "database management"],
    },
    "cs.DC": {
        "name": "Distributed, Parallel, and Cluster Computing",
        "group": "Computer Science",
        "description": "Covers fault-tolerance, distributed algorithms, parallel computation, and cluster computing.",
        "aliases": ["distributed computing", "parallel computing", "cloud computing", "cluster"],
    },
    "cs.DL": {
        "name": "Digital Libraries",
        "group": "Computer Science",
        "description": "Covers digital library design, document creation, and text archiving.",
        "aliases": ["digital libraries"],
    },
    "cs.DM": {
        "name": "Discrete Mathematics",
        "group": "Computer Science",
        "description": "Covers combinatorics, graph theory, and applications of probability.",
        "aliases": ["discrete math", "graph theory", "combinatorics"],
    },
    "cs.DS": {
        "name": "Data Structures and Algorithms",
        "group": "Computer Science",
        "description": "Covers data structures, analysis of algorithms, and algorithmic techniques.",
        "aliases": ["algorithms", "data structures", "dsa"],
    },
    "cs.ET": {
        "name": "Emerging Technologies",
        "group": "Computer Science",
        "description": "Covers alternative information processing (quantum, spin, photonic, biochemical computing).",
        "aliases": ["emerging tech", "quantum computing", "bio computing"],
    },
    "cs.FL": {
        "name": "Formal Languages and Automata Theory",
        "group": "Computer Science",
        "description": "Covers automata theory, formal language theory, grammars, and words.",
        "aliases": ["formal languages", "automata"],
    },
    "cs.GL": {
        "name": "General Literature",
        "group": "Computer Science",
        "description": "Covers introductory material, survey papers, predictions, biographies, and general computing.",
        "aliases": ["surveys", "general literature"],
    },
    "cs.GR": {
        "name": "Graphics",
        "group": "Computer Science",
        "description": "Covers computer graphics, rendering, modeling, and animation.",
        "aliases": ["graphics", "computer graphics", "rendering"],
    },
    "cs.GT": {
        "name": "Computer Science and Game Theory",
        "group": "Computer Science",
        "description": "Covers theoretical and applied algorithmic game theory, mechanism design, and learning in games.",
        "aliases": ["game theory", "mechanism design"],
    },
    "cs.HC": {
        "name": "Human-Computer Interaction",
        "group": "Computer Science",
        "description": "Covers human factors, user interfaces, collaborative computing, and UX.",
        "aliases": ["hci", "human computer interaction", "ui", "ux", "user interface"],
    },
    "cs.IR": {
        "name": "Information Retrieval",
        "group": "Computer Science",
        "description": "Covers search, indexing, retrieval, document content analysis, and recommender systems.",
        "aliases": ["ir", "information retrieval", "search engines", "recommender systems"],
    },
    "cs.IT": {
        "name": "Information Theory",
        "group": "Computer Science",
        "description": "Covers theoretical and experimental aspects of information theory and coding.",
        "aliases": ["information theory", "coding theory"],
    },
    "cs.LG": {
        "name": "Machine Learning",
        "group": "Computer Science",
        "description": "Covers all aspects of machine learning research (supervised, unsupervised, reinforcement learning, deep learning).",
        "aliases": ["ml", "machine learning", "deep learning", "reinforcement learning", "rl"],
    },
    "cs.LO": {
        "name": "Logic in Computer Science",
        "group": "Computer Science",
        "description": "Covers finite model theory, logics of programs, modal logic, and program verification.",
        "aliases": ["logic", "verification", "model checking"],
    },
    "cs.MA": {
        "name": "Multiagent Systems",
        "group": "Computer Science",
        "description": "Covers multiagent systems, distributed AI, intelligent agents, and coordinated interactions.",
        "aliases": ["multiagent", "multi-agent", "agents", "distributed ai"],
    },
    "cs.MM": {
        "name": "Multimedia",
        "group": "Computer Science",
        "description": "Covers multimedia systems, hypermedia, and interactive media.",
        "aliases": ["multimedia"],
    },
    "cs.MS": {
        "name": "Mathematical Software",
        "group": "Computer Science",
        "description": "Covers software environments and libraries for scientific and mathematical computing.",
        "aliases": ["mathematical software"],
    },
    "cs.NA": {
        "name": "Numerical Analysis",
        "group": "Computer Science",
        "description": "Covers numerical algorithms and scientific computing (alias for math.NA).",
        "aliases": ["numerical analysis"],
    },
    "cs.NE": {
        "name": "Neural and Evolutionary Computing",
        "group": "Computer Science",
        "description": "Covers neural networks, evolutionary algorithms, genetic algorithms, and adaptive behavior.",
        "aliases": ["neural networks", "evolutionary computing", "genetic algorithms"],
    },
    "cs.NI": {
        "name": "Networking and Internet Architecture",
        "group": "Computer Science",
        "description": "Covers computer communication networks, network architecture, protocols, and internet standards.",
        "aliases": ["networking", "networks", "internet"],
    },
    "cs.OH": {
        "name": "Other Computer Science",
        "group": "Computer Science",
        "description": "Classification for computer science papers that do not fit in specific subcategories.",
        "aliases": ["other cs"],
    },
    "cs.OS": {
        "name": "Operating Systems",
        "group": "Computer Science",
        "description": "Covers operating system kernels, storage management, and OS design.",
        "aliases": ["operating systems", "os"],
    },
    "cs.PF": {
        "name": "Performance",
        "group": "Computer Science",
        "description": "Covers performance measurement, queueing theory, and system evaluation.",
        "aliases": ["performance", "benchmarking"],
    },
    "cs.PL": {
        "name": "Programming Languages",
        "group": "Computer Science",
        "description": "Covers programming language semantics, compilers, type systems, and functional programming.",
        "aliases": ["programming languages", "compilers", "pl"],
    },
    "cs.RO": {
        "name": "Robotics",
        "group": "Computer Science",
        "description": "Covers kinematics, dynamics, control, perception, and planning for physical robots.",
        "aliases": ["robotics", "robots", "robot control"],
    },
    "cs.SC": {
        "name": "Symbolic Computation",
        "group": "Computer Science",
        "description": "Covers computer algebra systems and symbolic algorithms.",
        "aliases": ["symbolic computation", "computer algebra"],
    },
    "cs.SD": {
        "name": "Sound",
        "group": "Computer Science",
        "description": "Covers computing with sound, audio synthesis, sonification, and speech processing.",
        "aliases": ["sound", "audio", "computer music"],
    },
    "cs.SE": {
        "name": "Software Engineering",
        "group": "Computer Science",
        "description": "Covers software engineering design tools, metrics, testing, debugging, and environments.",
        "aliases": ["se", "software engineering", "testing", "devops"],
    },
    "cs.SI": {
        "name": "Social and Information Networks",
        "group": "Computer Science",
        "description": "Covers analysis and modeling of social networks, complex networks, and graph analytics.",
        "aliases": ["social networks", "network analysis", "graph neural networks"],
    },
    "cs.SY": {
        "name": "Systems and Control",
        "group": "Computer Science",
        "description": "Covers control systems analysis, simulation, and optimization (alias for eess.SY).",
        "aliases": ["systems and control", "control theory"],
    },

    # Electrical Engineering and Systems Science
    "eess.AS": {
        "name": "Audio and Speech Processing",
        "group": "Electrical Engineering and Systems Science",
        "description": "Theory and methods for processing audio, speech, and language signals.",
        "aliases": ["speech processing", "audio processing", "speech recognition"],
    },
    "eess.IV": {
        "name": "Image and Video Processing",
        "group": "Electrical Engineering and Systems Science",
        "description": "Algorithms and architectures for image, video, and multidimensional signal processing.",
        "aliases": ["image processing", "video processing", "medical imaging"],
    },
    "eess.SP": {
        "name": "Signal Processing",
        "group": "Electrical Engineering and Systems Science",
        "description": "Theory, algorithms, and application of signal and data analysis.",
        "aliases": ["signal processing", "dsp"],
    },
    "eess.SY": {
        "name": "Systems and Control",
        "group": "Electrical Engineering and Systems Science",
        "description": "Control system analysis, modeling, simulation, and optimization.",
        "aliases": ["eess control", "control systems"],
    },

    # Statistics
    "stat.ML": {
        "name": "Machine Learning (Stats)",
        "group": "Statistics",
        "description": "Statistical learning theory, high-dimensional estimation, and probabilistic modeling.",
        "aliases": ["stat ml", "statistical learning"],
    },
    "stat.AP": {
        "name": "Applications",
        "group": "Statistics",
        "description": "Applied statistics across biology, medicine, social sciences, and engineering.",
        "aliases": ["applied statistics"],
    },
    "stat.CO": {
        "name": "Computation",
        "group": "Statistics",
        "description": "Statistical computing, MCMC, variational inference, and computational algorithms.",
        "aliases": ["statistical computation", "mcmc"],
    },
    "stat.ME": {
        "name": "Methodology",
        "group": "Statistics",
        "description": "Statistical inference methods, hypothesis testing, and model selection.",
        "aliases": ["statistical methodology"],
    },
    "stat.TH": {
        "name": "Theory",
        "group": "Statistics",
        "description": "Asymptotic theory, non-parametric statistics, and probability foundations.",
        "aliases": ["statistical theory"],
    },

    # Mathematics
    "math.PR": {
        "name": "Probability",
        "group": "Mathematics",
        "description": "Theory and applications of probability and stochastic processes.",
        "aliases": ["probability", "stochastic processes"],
    },
    "math.OC": {
        "name": "Optimization and Control",
        "group": "Mathematics",
        "description": "Operations research, linear programming, optimal control, and game theory.",
        "aliases": ["optimization", "operations research"],
    },
    "math.ST": {
        "name": "Statistics Theory",
        "group": "Mathematics",
        "description": "Mathematical foundations of statistics and inference.",
        "aliases": ["math statistics"],
    },

    # Economics
    "econ.EM": {
        "name": "Econometrics",
        "group": "Economics",
        "description": "Econometric theory, micro-econometrics, and empirical economic modeling.",
        "aliases": ["econometrics"],
    },
    "econ.GN": {
        "name": "General Economics",
        "group": "Economics",
        "description": "General methodological, applied, and empirical contributions to economics.",
        "aliases": ["economics"],
    },
    "econ.TH": {
        "name": "Theoretical Economics",
        "group": "Economics",
        "description": "Theoretical contributions to decision theory, game theory, and market design.",
        "aliases": ["theoretical economics"],
    },
}


def resolve_category(query_or_code: str) -> Optional[str]:
    """Resolve a raw string (category code, full name, or alias) into a canonical arXiv category code.

    Examples:
        'cs.CL' -> 'cs.CL'
        'Natural Language Processing' -> 'cs.CL'
        'machine learning' -> 'cs.LG'
        'CV' -> 'cs.CV'
        'robotics' -> 'cs.RO'
    """
    if not query_or_code:
        return None
    
    clean = query_or_code.strip().lower()
    
    # 1. Exact match on code (case-insensitive)
    for code in ARXIV_TAXONOMY:
        if code.lower() == clean:
            return code

    # 2. Match on name or alias
    for code, info in ARXIV_TAXONOMY.items():
        if info["name"].lower() == clean:
            return code
        if any(alias == clean for alias in info.get("aliases", [])):
            return code

    # 3. Partial substring match on name or alias
    for code, info in ARXIV_TAXONOMY.items():
        if clean in info["name"].lower():
            return code
        if any(clean in alias for alias in info.get("aliases", [])):
            return code

    return None


def get_taxonomy_categories(group: str = "", query: str = "") -> list[dict]:
    """Get list of arXiv taxonomy categories filtered by group or keyword search."""
    results = []
    g_lower = group.strip().lower()
    q_lower = query.strip().lower()

    for code, info in ARXIV_TAXONOMY.items():
        grp = info["group"].lower()
        name = info["name"].lower()
        desc = info["description"].lower()
        aliases = [a.lower() for a in info.get("aliases", [])]

        matches_group = not g_lower or g_lower in grp
        matches_query = not q_lower or (
            q_lower in code.lower()
            or q_lower in name
            or q_lower in desc
            or any(q_lower in a for a in aliases)
        )

        if matches_group and matches_query:
            results.append({
                "code": code,
                "name": info["name"],
                "group": info["group"],
                "description": info["description"],
            })

    return results
