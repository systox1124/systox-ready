import streamlit as st
import streamlit.components.v1 as components
import pandas as pd

from PyPDF2 import PdfWriter, PdfReader
import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A2, landscape
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.rl_config import defaultPageSize

import locale
import time
import base64
from streamlit_pdf_reader import pdf_reader

st.set_page_config(page_title="SysTox-ready", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style> [data-testid="collapsedControl"] { display: none } </style> """, unsafe_allow_html=True, )

primaryColor = "#74AD61"
backgroundColor = '#FFFFFF'
secondaryBackgroundColor = '#74AD61'
textColor = "#050B69"



st._config.set_option(f'theme.backgroundColor' ,backgroundColor)
st._config.set_option(f'theme.primaryColor' ,primaryColor) 
st._config.set_option(f'theme.secondaryBackgroundColor' ,secondaryBackgroundColor)
st._config.set_option(f'theme.textColor' ,textColor)
language = "Fr"
df = pd.read_csv("systox-ready_translation.csv")

def show_pdf(file_path):
    with open(file_path, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
        pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="500" type="application/pdf"></iframe>'
        st.markdown(pdf_display, unsafe_allow_html=True)

def get_base64_image(path):
    with open(path, "rb") as f:
        data = f.read()
        return f"data:image/png;base64,{base64.b64encode(data).decode()}"

def get_text(df, tag, language):
    return df.loc[(df['tag']==tag) & (df["lang"]==language), "text"].iloc[0]

def get_dic_questions(df,tag,language,tagfigure):
    dic_questions = {}
    dic_questions['questions']=df[df.tag.str.contains('^'+tag)].loc[(df['lang']==language)]['text'].to_list()
    dic_questions['answers']=df[df.tag.str.contains('^'+tag)].loc[(df['lang']==language)]['propositions'].to_list()
    dic_questions['figure'] = df[df.tag.str.contains('^'+tagfigure)].loc[(df['lang']==language)]['text'].to_list()
    
    return dic_questions

def check_answer(df,tag,language,ans):
    check=0
    for i in range(len(ans)):
        if ans[i].strip() == df[df.tag.str.contains('^'+tag)].loc[(df['lang']==language)]['answer'].to_list()[i].strip():
            check+=1
    st.write(check)
    return check


def formulaire_questionnaire(df,tag,language,pdf,clickButton,keyButton,session_stateForm,tagfigure):
    tab_sec1, tab_sec2 = st.columns([3,3])
    with tab_sec1:
        source2=get_text(df, pdf,language)
        show_pdf(source2)
    with tab_sec2:
        fill_in_the_blanks = get_dic_questions(df,tag,language,tagfigure)
        ans = []
        mark_sec = 0
        for i,quest in enumerate(fill_in_the_blanks["questions"]):
            st.divider()
            st.markdown(
                """
                <style>
                hr {
                    border-color: """ + secondaryBackgroundColor + """;
                    border-width: 2px;
                }
                
                div[class*="stRadio"] > label > div[data-testid="stMarkdownContainer"] > p {
                    font-weight: bold;
                }
                </style>
                """,
                unsafe_allow_html=True,
            )
            try:
                st.image(fill_in_the_blanks['figure'][i])
            except:
                pass
            x = st.radio(quest,fill_in_the_blanks["answers"][i].split(";"))
            ans.append(x)
        st.button(get_text(df,'Check',language), on_click=clickButton, key=keyButton)
        if session_stateForm:
            if check_answer(df,tag,language,ans) == len(fill_in_the_blanks['questions']):
                st.success(get_text(df,'SuccessModule',language))
                mark = True
                return(mark)
            else:
                st.error(get_text(df,'EchecModule',language))
                mark = False
                return(mark)

def check_global(df,language,certificat):
    st.success(get_text(df,'SuccessGlobal',language))
    col1, col2 = st.columns([4,3])
    with col1:
        name = st.text_input(value = "", label = get_text(df,'Name',language))
        with col2:
            st.write(" ")
            st.write(" ")
            existing_pdf = PdfReader(open(certificat, "rb"))
            output = PdfWriter()
            packet = io.BytesIO()
            can = canvas.Canvas(packet, pagesize=landscape(A2))
            PAGE_WIDTH  = 1850
            can.setFont('Helvetica-Bold', 80)
            position_name = (PAGE_WIDTH - stringWidth(name,'Helvetica-Bold', 80))/2
            can.drawString(position_name, 530, name)
            #can.drawString(950, 530, str(longueur_name))
            can.setFont('Helvetica', 30)


            locale.setlocale(locale.LC_TIME,'')
            date_today=  time.strftime('%A %d/%m/%Y')
            can.setFont('Helvetica', 18)
            can.drawString(900, 290, date_today)
            can.save()
                    #move to the beginning of the StringIO buffer
            packet.seek(0)
                    # create a new PDF with Reportlab
            new_pdf = PdfReader(packet)
                    # read your existing PDF
                    
                    # add the "watermark" (which is the new pdf) on the existing page
            page = existing_pdf.pages[0]
            page.merge_page(new_pdf.pages[0])
            output.add_page(page)
            output_stream = open("certificat_"+name.replace(" ","_")+".pdf", "wb")
            output.write(output_stream)
            output_stream.close()
            with open("certificat_"+name.replace(" ","_")+".pdf", "rb") as pdf_file:
                PDFbyte = pdf_file.read()
                if name =="":
                    st.write(get_text(df,'NameError',language))
                else:
                    st.download_button(
                                label=get_text(df,'Downloadpdf',language),
                                data=PDFbyte,
                                file_name="certificat_"+name.replace(" ","_")+".pdf",
                                mime="application/pdf",)
#df.b.str.contains('^f')
# design tab (onglet)
st.markdown("""
<style>

	.stTabs [data-baseweb="tab-list"] {
		gap: 1px;
    }

	.stTabs [data-baseweb="tab"] {
		height: 80px;
        white-space: pre-wrap;
		background-color: #74AD61;
        color: #FFFFFF;
		border-radius: 10px 10px 10px 10px;
		gap: 1px;
		padding-top: 20px;
		padding-bottom: 20px;
        padding-left: 20px;
        padding-right: 20px;
        margin-top: 10px;
        margin-bottom: 10px;
        margin-right: 10px;
        font-size : 40 px !important;
    }

	.stTabs [aria-selected="true"] {
  		background-color: #FFFFFF;
        color : #74AD61;
	}
     .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
    font-size:1.5rem;
    font-weight: bold;
    }

</style>""", unsafe_allow_html=True)

#design navbar 
st.markdown("""
    <style>
        .block-container {
            padding-top: 0rem; 
            padding-bottom: 0rem; 
            padding-left: 3rem; 
            padding-right: 3rem;
        }
        header[data-testid="stHeader"] {
            visibility: hidden;
        }
        .bandeau {
            background-color: #74AD61;
            padding: 0px;
            margin: 0px;
            display: flex;
            align-items: center;
            justify-content: space-between; /* sépare logo-titre et menu */
            height: 120px;
            width: 100vw;
            position: relative;
            top: 0;
            left: 50%;
            right: 50%;
            margin-left: -50vw;
            margin-right: -50vw;
        }
        .logo-titre {
            display: flex;
            align-items: center;
            gap: 20px; /* plus grand écart entre logo et titre */
            margin-left: 50px; /* décalage global vers la droite */
        }
        .logo-titre img {
            border-radius: 10px;
            height: 80px;
        }
        .titre {
            color: #FFFFFF;
            font-size: 30px;
            font-weight: bold;
            white-space: nowrap;
        }
        .menu {
            display: flex;
            gap: 100px; /* espacement plus grand entre les liens */
            margin-left: auto; /* pousse le menu le plus à droite possible */
            margin-right: 50px; /* petit décalage du bord droit si souhaité */
        }
        .menu a {
            color: #FFFFFF;
            text-decoration: none;
            font-size: 30px; /* taille plus grande */
            font-weight: bold;
        }
        .menu a:hover {
            color: white;
        }
    </style>
""", unsafe_allow_html=True)
language = st.radio("", ["Fr","En"],horizontal=True, index=0)

st.markdown(f"""
    <div class="bandeau">
            <div class="logo-titre">
            <img src="{get_base64_image('img/logo_systox.png')}">
            <div class="titre">{get_text(df, "pagetitle",language)}</div>
        </div>
        <div class="menu">
            <a href="?page=Home" target="_self">{get_text(df, "navHome",language)}</a>
            <a href="?page=Contact" target="_self">{get_text(df, "navContact",language)}</a>
        </div>
    </div>
""", unsafe_allow_html=True)
st.markdown(
    """
   
    """,
    unsafe_allow_html=True
)

query_params = st.query_params
page = query_params.get("page", "Home")

if page == "Home":
    if 'clicked_sec' not in st.session_state:
        st.session_state.clicked_sec = False
    def click_button_sec():
        st.session_state.clicked_sec = True 

    if 'clicked_fair' not in st.session_state:
        st.session_state.clicked_fair = False
    def click_button_fair():
        st.session_state.clicked_fair = True 

    if 'clicked_eco' not in st.session_state:
        st.session_state.clicked_eco = False
    def click_button_eco():
        st.session_state.clicked_eco = True
        
    if 'clicked_sh' not in st.session_state:
        st.session_state.clicked_sh = False
    def click_button_sh():
        st.session_state.clicked_sh = True

    if st.session_state.clicked_fair == True or st.session_state.clicked_sec == True or st.session_state.clicked_eco == True or st.session_state.clicked_sh == True:
        st.session_state.form_finish = True
    else:
        st.session_state.form_finish = False
    tab_security, tab_fair, tab_sh, tab_eco = st.tabs([get_text(df,'TitleSecurity',language), get_text(df,'TitleFair',language), get_text(df,'TitleUnix',language), get_text(df,'TitleSob',language)])
    with st.form(key = "myform_securite"):
        with tab_security:
            mark_security = formulaire_questionnaire(df,'Qsecurity',language,"pdfsecurity", click_button_sec, "check_sec",st.session_state.clicked_sec,"Qfiguresecurity")
        with tab_fair:
            mark_fair = formulaire_questionnaire(df,'Qfair',language,"pdffair", click_button_fair, "check_fair",st.session_state.clicked_fair,"Qfigurefair")
        with tab_sh:
            mark_ssh = formulaire_questionnaire(df,'Qunix',language,"pdfunix", click_button_sh, "check_sh",st.session_state.clicked_sh,"Qfigureunix")
        with tab_eco:
            mark_eco = formulaire_questionnaire(df,'Qeco',language,"pdfeco", click_button_eco, "check_eco",st.session_state.clicked_eco,"Qfigureeco")

    if st.session_state.form_finish == True:                      
        if mark_eco and mark_fair and mark_ssh and mark_security:
               check_global(df,language,"success_template.pdf")
        else:
            st.error(get_text(df,'EchecGlobal',language))
 
if page =="Contact":
    vide, left, right, vide = st.columns([4,4,3,4])
    with left:
        st.header("Contact us")
        st.write("Karine Audouze & Florence Jornod")
        st.write("Feel free to send us any comment about this work ! systox[at]parisdescartes[dot]fr")
        st.write("This work result of the Hackathon 2024 organized by SysTox Team. Thanks to all participants")
    with right: 
        st.markdown(f"""
        <a href="https://systox.u-paris-sciences.fr"> <img src="{get_base64_image('./img/logo_systox.png')}" /></a>
    """,unsafe_allow_html=True)            
            
with st.container():
    st.markdown(f"""
        <style>
            .footer-banner {{
                background: #74AD61;
                padding: 1.1 rem 0; /* hauteur verticale + pas de padding latéral */
                color: white;
                border-radius: 0px 0px 0 0;
                bottom: 0; /* en bas de la fenêtre */
                left: 0;
                width: 100%; /* largeur totale */
                z-index: 9999; /* au-dessus du contenu */
            }}
            .footer-row {{
                display: flex;
                justify-content: center;
                gap: 3rem;
                flex-wrap: wrap;
                align-items: center;
                padding-top: 10px; 
            }}
            .footer-row img {{
                height: 40px; /* taille des logos */
                background: white;
                padding: 4px;
                margin: 10px;
                border-radius: 5px;
                text-align: justify;
            }}
        </style>
        <div class="footer-banner">
            <div class="footer-row">
                <a href="https://u-paris.fr"> <img src="{get_base64_image('./img/logo_UPCite.jpg')}" /></a>
                <a href="https://www.inserm.fr"> <img src="{get_base64_image('./img/Inserm.png')}" /></a>
                <a href="https://systox.u-paris-sciences.fr"> <img src="{get_base64_image('./img/logo_systox.png')}" /></a>
            </div>
        </div>
    """, unsafe_allow_html=True)

