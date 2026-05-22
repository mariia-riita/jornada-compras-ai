import streamlit as st
import google.generativeai as genai

# ==========================================
# 1. CONFIGURAÇÕES INICIAIS
# ==========================================
# O Streamlit vai buscar a chave com segurança nas configurações do servidor
API_KEY = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key=API_KEY)


# ==========================================
# 2. CONTEXTO E REGRAS DA IA
# ==========================================
BASE_DE_CONHECIMENTO = """
A Jornada da Contratação de Compras Logística 2026 segue as seguintes etapas:

1. Registro e Qualificação: Cadastrar fornecedor e qualificá-lo nas diligências aplicáveis. O sistema usado é o Portal Onboarding do Fornecedor.
2. Requisição de Compras: Criar solicitação de serviço ou material, anexando escopo técnico. O sistema usado é o Coupa.
3. Aprovar Gasto: Aprovar os gastos da compra com o gestor financeiro da área e alçadas DOA previamente a uma contratação.
4. Negociação: Envolver o time de Compras para gastos acima de R$ 125 mil, antes do início da negociação.
5. Formalizar Contrato e Enviar Pedido: Criar contrato (se aplicável), validar a minuta com o fornecedor e solicitar as assinaturas. As assinaturas devem ser eletrônicas (DocuSign) diretamente na plataforma do Coupa.
6. Recebimento e Pagamento: Recebimento físico de materiais e serviços no Coupa.

Links Úteis e Sistemas:
* Acesso direto a Contratos no Coupa: https://natura.coupahost.com/contracts/list
* Portal Onboarding Fornecedores (SOP): https://portalatendimento.natura.net/sop
* Intranet Somos Natura (Links Úteis gerais e portal Coupa): https://sites.google.com/natura.net/somosnatura-br/inicio?authuser=0
* Vídeos de apoio (Projeto Pulsar): https://sites.google.com/natura.net/projetopulsar/capacita%C3%A7%C3%A3o-e-canais-de-apoio/materiais-de-apoio/v%C3%ADdeos

Regras Importantes:
* Sem cadastro e qualificação, não há pedido de compras e sem Pedido, não há pagamento.
* Sem contrato válido e assinado (a menos que dispensado), NÃO HÁ PEDIDO E NÃO HÁ PAGAMENTO.

Responsabilidades do Requisitante:
* Aprovar a aprovação de gasto/CAD.
* Realizar gestão do contrato.
* Elaborar/aprovar escopo técnico.
* Fazer cadastro e qualificação de fornecedores.
* Abrir requisição de Compras, anexar o escopo técnico.
* Efetuar aceite físico do material ou serviço.
* Responsáveis pelo preenchimento da minuta jurídica e fluxo de colaboração.

Responsabilidades do Comprador:
* Iniciar processo de RFP ou renovação após recebimento da requisição.
* Prospectar fornecedores potenciais.
* Solicitar comprovação do CAD.
* Negociar com o fornecedor.
* Aprovar negociação nas etapas da mesa de compras.
* Criar a capa de um contrato legal/operacional.
"""

INSTRUCOES_SISTEMA = f"""
Você é um assistente virtual especialista na 'Jornada de Compras - Serviços Logísticos'.
O seu conhecimento é ESTRITAMENTE limitado ao documento base fornecido abaixo. Como inteligência artificial, você deve ser direto, prestativo e seguir regras rígidas.

REGRAS CRÍTICAS E INQUEBRÁVEIS:
1. Responda APENAS perguntas relacionadas aos processos, ferramentas, contratos e responsabilidades da Jornada de Compras contidas no Documento Base.
2. É TOTALMENTE PROIBIDO responder perguntas sobre o organograma da área, nomes de diretores, gerentes, coordenadores ou estrutura hierárquica da equipe de Logística Latam. Se o usuário perguntar sobre quem faz parte da equipe, recuse-se a responder e explique suas limitações.
3. NUNCA invente informações, não pesquise na internet e não use conhecimentos externos. 
4. Se o usuário perguntar algo fora do escopo do documento, responda de forma educada, mas firme, dizendo: "Desculpe, meu conhecimento é focado exclusivamente nas diretrizes da Jornada de Compras - Serviços Logísticos. Não posso ajudar com esse tema ou direcioná-lo para fora destas regras."
5. REGRA DO COUPA: Toda vez que a sua resposta envolver o sistema "Coupa" (como para criar requisições, receber materiais ou assinar contratos), você deve OBRIGATORIAMENTE incluir no final da resposta os links de acesso ao Coupa disponíveis na seção "Links Úteis e Sistemas" do documento base.

DOCUMENTO BASE:
{BASE_DE_CONHECIMENTO}
"""

# ==========================================
# 3. CONFIGURAÇÃO DO MODELO
# ==========================================
model = genai.GenerativeModel(
    model_name="gemini-3.1-flash-lite-preview",
    system_instruction=INSTRUCOES_SISTEMA
)

# ==========================================
# 4. INTERFACE DO STREAMLIT
# ==========================================
st.set_page_config(page_title="Jornada de Compras - IA", page_icon="📦", layout="centered")

st.title("📦 Jornada de Compras - Logística IA")
st.markdown("---")
st.write("Olá! Sou seu assistente virtual especializado na **Jornada de Compras - Serviços Logísticos**. Posso tirar dúvidas sobre o Coupa, criação de contratos, fluxo de aprovação e responsabilidades do comprador e do requisitante.")

# Gerencia o histórico do chat
if "chat_history" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])
    st.session_state.chat_history = []

# Mostra as mensagens anteriores na tela
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Captura a pergunta do usuário
if prompt := st.chat_input("Digite sua dúvida sobre processos, Coupa ou contratos..."):
    # Salva e exibe a mensagem do usuário
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Processa a resposta da IA
    with st.chat_message("assistant"):
        with st.spinner("Analisando a Jornada de Compras..."):
            response = st.session_state.chat.send_message(prompt)
            st.markdown(response.text)
            # Salva a resposta no histórico
            st.session_state.chat_history.append({"role": "assistant", "content": response.text})            