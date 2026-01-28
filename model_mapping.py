name_map = {
  # DeepSeek
  "DeepSeek R1 0528 (May '25) 06/01/2025": "DeepSeek-R1",
  "DeepSeek R1 0528 (May '25) 09/01/2025": "DeepSeek-R1",
  "DeepSeek R1 01/01/2025": "DeepSeek-R1",
  "DeepSeek R1 03/01/2025": "DeepSeek-R1",
  "DeepSeek R1 10/01/2025": "DeepSeek-R1",

  "DeepSeek V3 (Mar' 25) 04/01/2025": "DeepSeek-V3-0324",  # likely March 24 build
  "DeepSeek V3 (Dec '24) 01/01/2025": "DeepSeek-V3",

  "DeepSeek R1 Distill Llama 70B 02/01/2025": "DeepSeek-R1-Distill-Llama-70B",
  "DeepSeek R1 Distill Llama 70B 03/01/2025": "DeepSeek-R1-Distill-Llama-70B",
  "DeepSeek R1 Distill Llama 70B 04/01/2025": "DeepSeek-R1-Distill-Llama-70B",
  "DeepSeek R1 Distill Llama 70B 07/01/2025": "DeepSeek-R1-Distill-Llama-70B",
  "DeepSeek R1 Distill Llama 70B 10/01/2025": "DeepSeek-R1-Distill-Llama-70B",

  "DeepSeek R1 Distill Qwen 14B 03/01/2025": "DeepSeek-R1-Distill-Qwen-14B",
  "DeepSeek R1 Distill Qwen 14B 06/01/2025": "DeepSeek-R1-Distill-Qwen-14B",
  "DeepSeek R1 Distill Qwen 14B 10/01/2025": "DeepSeek-R1-Distill-Qwen-14B",

  # Meta Llama
  "Llama 4 Scout 04/01/2025": "Llama-4-Scout-17B-16E-Instruct",
  "Llama 4 Scout 06/01/2025": "Llama-4-Scout-17B-16E-Instruct",

  "Llama 4 Maverick 04/01/2025": "Llama-4-Maverick-17B-128E-Instruct",
  "Llama 4 Maverick 06/01/2025": "Llama-4-Maverick-17B-128E-Instruct",

  "Llama 3.1 405B 07/01/2024": "Llama-3.1-405B-Instruct",
  "Llama 3.1 405B 09/01/2024": "Llama-3.1-405B-Instruct",
  "Llama 3.1 405B 11/01/2024": "Llama-3.1-405B-Instruct",
  "Llama 3.1 405B 12/01/2024": "Llama-3.1-405B-Instruct",
  "Llama 3.1 405B 04/01/2025": "Llama-3.1-405B-Instruct",

  "Llama 3.1 70B 07/01/2024": "Llama-3.1-70B-Instruct",
  "Llama 3.1 70B 08/01/2024": "Llama-3.1-70B-Instruct",
  "Llama 3.1 70B 09/01/2025": "Llama-3.1-70B-Instruct",

  "Llama 3.1 8B 07/01/2024": "Llama-3.1-8B-Instruct",
  "Llama 3.1 8B 04/01/2025": "Llama-3.1-8B-Instruct",
  "Llama 3.1 8B 09/01/2025": "Llama-3.1-8B-Instruct",

  "Llama 3.3 70B 12/01/2024": "Llama-3.3-70B-Instruct",
  "Llama 3.3 70B 01/01/2025": "Llama-3.3-70B-Instruct",
  "Llama 3.3 70B 03/01/2025": "Llama-3.3-70B-Instruct",
  "Llama 3.3 70B 10/01/2025": "Llama-3.3-70B-Instruct",

  "Llama 3.2 90B (Vision) 10/01/2024": None,  # not in table_2 list

  "Llama 3 70B 05/01/2024": "Llama-3-70B-Instruct",
  "Llama 3 70B 07/01/2024": "Llama-3-70B-Instruct",
  "Llama 3 70B 09/01/2024": "Llama-3-70B-Instruct",
  "Llama 3 70B 12/01/2024": "Llama-3-70B-Instruct",

  "Llama 3 8B 04/01/2024": "Llama-3-8B-Instruct",
  "Llama 3 8B 05/01/2024": "Llama-3-8B-Instruct",
  "Llama 3 8B 07/01/2024": "Llama-3-8B-Instruct",
  "Llama 3 8B 12/01/2024": "Llama-3-8B-Instruct",
  "Llama 3 8B 05/01/2025": "Llama-3-8B-Instruct",

  "Llama 2 Chat 70B 05/01/2024": None,  # table_2 doesn't list Llama-2-Chat-70B

  # Qwen
  "Qwen2 72B 09/01/2024": "Qwen2-72B-Instruct",
  "Qwen2 72B 11/01/2024": "Qwen2-72B-Instruct",
  "Qwen2 72B 12/01/2024": "Qwen2-72B-Instruct",
  "Qwen2 72B 04/01/2025": "Qwen2-72B-Instruct",

  "Qwen2.5 72B 10/01/2024": "Qwen2.5-72B-Instruct",
  "Qwen2.5 72B 11/01/2024": "Qwen2.5-72B-Instruct",
  "Qwen2.5 72B 09/01/2025": "Qwen2.5-72B-Instruct",

  "Qwen2.5 Instruct 32B 04/01/2025": "Qwen2.5-32B-Instruct",

  "Qwen3 235B A22B (Reasoning) 07/01/2024": None,  # not in table_2 list
  "Qwen3 235B A22B (Reasoning) 06/01/2025": None,  # not in table_2 list

  # Google Gemma
  "Gemma 3 27B 04/01/2025": "Gemma-3-27B-IT",

  "Gemma 2 27B 08/01/2024": "Gemma-2-27B-IT",
  "Gemma 2 27B 03/01/2025": "Gemma-2-27B-IT",

  "Gemma 2 9B 07/01/2024": "Gemma-2-9B-IT",
  "Gemma 2 9B 08/01/2024": "Gemma-2-9B-IT",
  "Gemma 2 9B 12/01/2024": "Gemma-2-9B-IT",

  # Microsoft Phi
  "Phi-4 01/01/2025": "Phi-4",
  "Phi-3 Medium 14B 08/01/2024": "Phi-3-Medium-128k-Instruct",

  # Mistral / Mixtral
  "Mixtral 8x7B 04/01/2024": None,  # table_2 has Mixtral-8x22B, not 8x7B
  "Mixtral 8x7B 05/01/2024": None,
  "Mixtral 8x7B 11/01/2024": None,

  "Ministral 8B 11/01/2024": "Ministral-8B-Instruct-2410",

  "Mistral Small (Sep '24) 10/01/2024": None,  # table_2 has Mistral-Small-2402 and Small-3.1-24B-2503
  "Mistral Small (Sep '24) 12/01/2024": None,

  "Magistral Small 06/01/2025": None,  # not in table_2 list

  "Mistral 7B 07/01/2024": None,       # not in table_2 list
  "Mistral 7B 12/01/2024": None,
  "Mistral 7B 09/01/2025": None,

  # Kimi
  "Kimi K2 07/01/2025": None,  # table_2 has Kimi-k1.5, not K2
  "Kimi K2 09/01/2025": None,
}
