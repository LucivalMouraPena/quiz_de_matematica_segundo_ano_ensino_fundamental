import streamlit as st

# Configuração da página
st.set_page_config(
    page_title="Quiz de Matemática - Novas Aventuras!",
    page_icon="✏️",
    layout="centered"
)

# Estilização CSS personalizada com correção para o Modo Escuro (Dark Mode)
st.markdown("""
    <style>
    .main {
        background-color: #f0f8ff;
    }
    h1 {
        color: #2e8b57;
        text-align: center;
        font-family: 'Comic Sans MS', cursive, sans-serif;
    }
    .stRadio > label {
        font-size: 18px !important;
        font-weight: bold;
        color: #333333;
    }
    .custom-box {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
        border-left: 5px solid #2e8b57;
        color: #333333; /* Força o texto do enunciado a ser sempre escuro e visível */
    }
    /* Estilização extra para garantir visibilidade de textos internos das caixas */
    .custom-box strong {
        color: #1e5c3a;
    }
    </style>
""", unsafe_allow_html=True)

# Dados do Quiz - 10 Questões Completamente Novas!
quiz_data = {
    "questions": [
        {
            "questionNumber": 1,
            "question": "Aninha separou 15 pecinhas de bloco azuis e 13 pecinhas vermelhas para construir um castelo. Quantas pecinhas ela tem ao todo?",
            "options": ["28 pecinhas", "25 pecinhas", "18 pecinhas", "2 pecinhas"],
            "correct": "28 pecinhas",
            "hint": "Junte as unidades (5 + 3) e depois junte as dezenas (1 + 1) para achar o total.",
            "rationale": "Somando as 15 pecinhas azuis com as 13 vermelhas (15 + 13), encontramos o total de 28 pecinhas."
        },
        {
            "questionNumber": 2,
            "question": "O vovô comprou duas dezenas de ovos na feira para fazer um bolo. Quantos ovos ele comprou no total?",
            "options": ["10 ovos", "12 ovos", "20 ovos", "22 ovos"],
            "correct": "20 ovos",
            "hint": "Se uma dezena vale 10, quanto valem duas dezenas juntas?",
            "rationale": "Uma dezena é igual a 10. Portanto, duas dezenas são 10 + 10, que dá 20."
        },
        {
            "questionNumber": 3,
            "question": "Olhando para uma casquinha de sorvete de cabeça para baixo, qual forma geométrica ela lembra?",
            "options": ["Quadrado", "Círculo", "Triângulo", "Retângulo"],
            "correct": "Triângulo",
            "hint": "Pense na forma que tem 3 bicos (pontas) e 3 lados retos.",
            "rationale": "A casquinha de sorvete tem um formato cônico que, quando desenhado no papel, se parece com um triângulo."
        },
        {
            "questionNumber": 4,
            "question": "Enzo levou uma caixinha com 18 biscoitos para o lanche da escola. Ele distribuiu 7 biscoitos com seus amigos. Quantos restaram para ele?",
            "options": ["25 biscoitos", "11 biscoitos", "10 biscoitos", "12 biscoitos"],
            "correct": "11 biscoitos",
            "hint": "Como ele distribuiu, a quantidade diminuiu. Faça uma conta de menos: 18 tira 7.",
            "rationale": "Subtraindo os 7 biscoitos doados do total de 18 (18 - 7), restam exatamente 11 biscoitos."
        },
        {
            "questionNumber": 5,
            "question": "Descubra o segredo da sequência e ache o número que falta: 5, 10, 15, __, 25, 30.",
            "options": ["16", "18", "20", "22"],
            "correct": "20",
            "hint": "Essa sequência está pulando de 5 em 5. Adicione 5 ao número 15.",
            "rationale": "Contando de 5 em 5, após o 15 vem o 20 (15 + 5 = 20)."
        },
        {
            "questionNumber": 6,
            "question": "Sofia quer comprar um gibi que custa 5 reais. Ela tem uma nota de 2 reais. Quantos reais ainda faltam para ela conseguir comprar o gibi?",
            "options": ["2 reais", "3 reais", "4 reais", "7 reais"],
            "correct": "3 reais",
            "hint": "Pense em quanto falta para o número 2 chegar até o número 5.",
            "rationale": "Para descobrir a diferença, fazemos 5 menos 2 (5 - 2), que resulta em 3 reais faltantes."
        },
        {
            "questionNumber": 7,
            "question": "Gabi foi dormir e o relógio do quarto marcava 8 horas em ponto. Qual número o ponteiro GRANDE do relógio estava apontando?",
            "options": ["8", "6", "12", "3"],
            "correct": "12",
            "hint": "Quando uma hora é exata (em ponto), o ponteiro dos minutos sempre aponta para o topo do relógio.",
            "rationale": "No relógio analógico, o ponteiro grande aponta para o 12 sempre que a hora for exata."
        },
        {
            "questionNumber": 8,
            "question": "Leo estava jogando amarelinha e pulou da casa 15 para a frente, avançando mais 4 casas. Em qual casa ele pisou agora?",
            "options": ["19", "18", "16", "20"],
            "correct": "19",
            "hint": "Avance 4 números contando para a frente a partir do 15.",
            "rationale": "Somando as 4 casas avançadas ao número 15 (15 + 4), o Leo chega na casa 19."
        },
        {
            "questionNumber": 9,
            "question": "Duda ganhou 3 pacotinhos de figurinhas. Cada pacotinho vem com 5 figurinhas dentro. Quantas figurinhas ela ganhou ao todo?",
            "options": ["8 figurinhas", "10 figurinhas", "15 figurinhas", "20 figurinhas"],
            "correct": "15 figurinhas",
            "hint": "Você pode somar o número 5 três vezes: 5 + 5 + 5.",
            "rationale": "Somando as figurinhas dos 3 pacotes (5 + 5 + 5), chegamos ao total de 15 figurinhas."
        },
        {
            "questionNumber": 10,
            "question": "Olhe para os números das casas da rua: 12, 18, 24 e 35. Qual desses números é ÍMPAR?",
            "options": ["12", "18", "24", "35"],
            "correct": "35",
            "hint": "Lembre-se: os números ímpares são aqueles que terminam com os algarismos 1, 3, 5, 7 ou 9.",
            "rationale": "O número 35 termina com o algarismo 5, o que o torna um número ímpar. Todos os outros terminam em números pares."
        }
    ]
}

# Título do App
st.markdown("<h1>✏️ Novas Aventuras de Matemática! 🧮</h1>", unsafe_allow_html=True)
st.write("---")

# Inicializa as respostas na sessão
if 'respostas' not in st.session_state:
    st.session_state.respostas = {}

# Renderização das perguntas
for item in quiz_data["questions"]:
    q_num = item["questionNumber"]
    
    st.markdown(f"""
        <div class="custom-box">
            <strong>Questão {q_num}:</strong><br>{item['question']}
        </div>
    """, unsafe_allow_html=True)
    
    with st.expander(f"💡 Precisa de uma dica para a Questão {q_num}?"):
        st.info(item["hint"])
    
    escolha = st.radio(
        "Escolha a opção correta:",
        options=item["options"],
        key=f"q_{q_num}",
        index=None,
        label_visibility="collapsed"
    )
    
    st.session_state.respostas[q_num] = escolha
    st.write("")

st.write("---")

# Botão de Enviar
if st.button("🏁 Corrigir meu Quiz!", type="primary", use_container_width=True):
    pontuacao = 0
    total_perguntas = len(quiz_data["questions"])
    
    st.markdown("### 📊 Resultado da Correção:")
    
    for item in quiz_data["questions"]:
        q_num = item["questionNumber"]
        resp_usuario = st.session_state.respostas.get(q_num)
        
        if resp_usuario == item["correct"]:
            st.success(f"✅ **Questão {q_num}: Correto!** Você escolheu '{resp_usuario}'.")
            pontuacao += 1
        elif resp_usuario is None:
            st.warning(f"⚠️ **Questão {q_num}: Não respondida.**")
        else:
            st.error(f"❌ **Questão {q_num}: Incorreto.** Você escolheu '{resp_usuario}'.")
            st.markdown(f"*Explicação:* {item['rationale']}")
            
    # Feedback animado final
    if pontuacao == total_perguntas:
        st.balloons()
        st.success("🏆 Perfeito! Você acertou tudo! Parabéns! 🎉")
    elif pontuacao >= total_perguntas / 2:
        st.info("👍 Muito bem! Você foi muito bem, continue praticando!")
    else:
        st.warning("💪 Não desanime! Reveja as explicações e tente novamente para melhorar.")
        
    st.metric(label="Sua Pontuação Final", value=f"{pontuacao} de {total_perguntas}")