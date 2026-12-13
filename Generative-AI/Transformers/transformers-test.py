"""
Demonstrates core Transformer concepts from Lecture 5.1:
1. Self-Attention inspection ("it" -> "animal")
2. BERT (encoder-only): sentiment classification, masked word prediction, and embeddings
3. GPT (decoder-only): next-token text generation
4. T5 (encoder-decoder): text-to-text summarization and translation
"""

import torch
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    BertForMaskedLM,
    BertModel,
    GPT2LMHeadModel,
    T5ForConditionalGeneration,
    pipeline,
)


def inspect_self_attention(sentence: str = "The animal didn't cross the street because it was tired"):
    """
    Shows how self-attention lets tokens attend across the full sequence at once,
    rather than reading sequentially one step at a time like an RNN.
    """
    print("\n=== 1. Self-Attention Inspection (BERT) ===")
    model_name = "bert-base-uncased"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = BertModel.from_pretrained(model_name, output_attentions=True)
    model.eval()

    inputs = tokenizer(sentence, return_tensors="pt")
    tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])

    with torch.no_grad():
        outputs = model(**inputs)

    # outputs.attentions is a tuple of (num_layers) tensors of shape:
    # (batch_size, num_heads, seq_len, seq_len)
    last_layer_attn = outputs.attentions[-1][0]  # shape: (num_heads, seq_len, seq_len)
    avg_head_attn = last_layer_attn.mean(dim=0)  # average across parallel attention heads

    print("Tokens:", tokens)
    if "it" in tokens:
        it_idx = tokens.index("it")
        scores = avg_head_attn[it_idx]
        top_k = torch.topk(scores, k=min(5, len(tokens)))
        print(f"\nTop tokens attended to by '{tokens[it_idx]}' (averaged across heads, last layer):")
        for score, idx in zip(top_k.values, top_k.indices):
            print(f"  -> '{tokens[idx.item()]}': {score.item():.4f}")


def demo_bert_family():
    """
    BERT (encoder-only): bidirectional context.
    Great for classification, embeddings, and masked-token understanding.
    """
    print("\n=== 2. BERT Family (Encoder-Only: Understanding & Embeddings) ===")

    # A. Sentiment classification via pipeline
    clf = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
    sample_review = "The delivery was late again, and the box arrived crushed."
    print("Sentiment:", clf(sample_review))

    # B. Masked language modeling (filling in a missing word using left + right context)
    mlm_model_name = "bert-base-uncased"
    mlm_tokenizer = AutoTokenizer.from_pretrained(mlm_model_name)
    mlm_model = BertForMaskedLM.from_pretrained(mlm_model_name)
    mlm_model.eval()

    masked_text = "The animal didn't cross the street because [MASK] was tired."
    encoded = mlm_tokenizer(masked_text, return_tensors="pt")
    mask_token_index = (encoded["input_ids"][0] == mlm_tokenizer.mask_token_id).nonzero(as_tuple=True)[0]

    with torch.no_grad():
        logits = mlm_model(**encoded).logits

    mask_logits = logits[0, mask_token_index, :]
    top_tokens = torch.topk(mask_logits, k=3, dim=-1)
    print(f"Masked input: {masked_text}")
    for token_id, score in zip(top_tokens.indices[0], torch.softmax(top_tokens.values[0], dim=-1)):
        word = mlm_tokenizer.decode([token_id.item()]).strip()
        print(f"  Predicted '{word}' (prob: {score.item():.4f})")

    # C. Dense sentence embedding (mean pooling over token hidden states)
    emb_tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
    emb_model = BertModel.from_pretrained("bert-base-uncased")
    emb_model.eval()

    texts = ["cheap flights to London", "low-cost airfare to London"]
    emb_inputs = emb_tokenizer(texts, padding=True, truncation=True, return_tensors="pt")
    with torch.no_grad():
        hidden_states = emb_model(**emb_inputs).last_hidden_state
        mask = emb_inputs["attention_mask"].unsqueeze(-1).expand(hidden_states.size()).float()
        embeddings = (hidden_states * mask).sum(dim=1) / mask.sum(dim=1).clamp(min=1e-9)
        embeddings = torch.nn.functional.normalize(embeddings, p=2, dim=1)

    cosine_sim = torch.matmul(embeddings[0], embeddings[1]).item()
    print(f"Embedding shape: {tuple(embeddings.shape)} | Cosine similarity: {cosine_sim:.4f}")


def demo_gpt_family():
    """
    GPT (decoder-only): causal (left-to-right) attention, predicts the next token.
    Best for free-text generation, drafting, code, and chat.
    """
    print("\n=== 3. GPT Family (Decoder-Only: Next-Token Generation) ===")
    model_name = "gpt2"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = GPT2LMHeadModel.from_pretrained(model_name)
    model.eval()

    # GPT-2 has no pad token by default; map pad_token to eos_token for clean batching/generation
    tokenizer.pad_token = tokenizer.eos_token
    model.config.pad_token_id = tokenizer.eos_token_id

    prompt = "In a production Kubernetes cluster, self-healing works by"
    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        generated_ids = model.generate(
            **inputs,
            max_new_tokens=45,
            do_sample=True,
            temperature=0.7,
            top_p=0.9,
            repetition_penalty=1.15,
        )

    print("Prompt:", prompt)
    print("Generated:\n", tokenizer.decode(generated_ids[0], skip_special_tokens=True))


def demo_t5_family():
    """
    T5 (encoder-decoder): encodes input text and decodes target text.
    Treats tasks as text-to-text prompts ("summarize: ...", "translate English to German: ...").
    """
    print("\n=== 4. T5 Family (Encoder-Decoder: Text-to-Text) ===")
    model_name = "t5-small"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = T5ForConditionalGeneration.from_pretrained(model_name)
    model.eval()

    # A. Summarization
    article = (
        "summarize: Transformers process all input tokens in parallel using self-attention "
        "instead of reading sequentially like recurrent neural networks. Multi-head attention "
        "allows the model to attend to different syntactic and semantic relationships simultaneously, "
        "while positional encoding preserves token order."
    )
    sum_inputs = tokenizer(article, max_length=512, truncation=True, return_tensors="pt")
    with torch.no_grad():
        sum_ids = model.generate(**sum_inputs, max_new_tokens=50, num_beams=4, early_stopping=True)
    print("T5 Summary:", tokenizer.decode(sum_ids[0], skip_special_tokens=True))

    # B. Translation (task prefix controls behavior in T5)
    translation_prompt = "translate English to German: The deployment succeeded without errors."
    tr_inputs = tokenizer(translation_prompt, return_tensors="pt")
    with torch.no_grad():
        tr_ids = model.generate(**tr_inputs, max_new_tokens=50, num_beams=4)
    print("T5 Translation (EN -> DE):", tokenizer.decode(tr_ids[0], skip_special_tokens=True))


def how_to_choose_summary():
    """Quick reference matching task needs to model families."""
    print("\n=== 5. Quick Decision Guide ===")
    guide = [
        ("Free text / chat / code generation", "Decoder-only (GPT-style)"),
        ("Classification / embeddings / search", "Encoder-only (BERT-style)"),
        ("Summarization / translation / seq2seq", "Encoder-Decoder (T5-style)"),
    ]
    for task, family in guide:
        print(f"  - {task:<38} -> {family}")


if __name__ == "__main__":
    inspect_self_attention()
    demo_bert_family()
    demo_gpt_family()
    demo_t5_family()
    how_to_choose_summary()