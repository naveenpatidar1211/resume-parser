from django.test import TestCase
# import docx2pdf
from docx import Document
from docx.shared import RGBColor,Pt
from docx.enum.style import WD_STYLE_TYPE
from docx.shared import Inches
from django.http import FileResponse,HttpResponse
import io
import re
from pathlib import Path
import os
from django.conf import settings
import requests
from docx.image.image import Image, _ImageHeaderFactory
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import docx
import subprocess
from docx.shared import Pt
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from PyPDF2 import PdfFileReader, PdfFileWriter
from PyPDF2.generic import IndirectObject, TextStringObject, NumberObject
from PyPDF2 import PdfReader, PdfWriter
from io import BytesIO
from docx.shared import RGBColor, Pt
from docx.enum.table import WD_ALIGN_VERTICAL, WD_ALIGN_VERTICAL

# os.makedirs('static')
def docx_creater(email,phone_number,name,address,date_of_birth,experience,educate,skill,train,languages,company_name,resume_logo,email1,phone_no):
    document = Document()
   
    section = document.sections[0]
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)
    section.top_margin = Inches(100)
    section.bottom_margin = Inches(0.75)
   
    space = " "*7

    header_style = document.styles.add_style('NewStyle', WD_STYLE_TYPE.PARAGRAPH)
    header_style.font.name = 'Verdana'
    header_style.font.bold = True
    header_style.font.size = Pt(21.5)
    header_style.font.color.rgb = RGBColor(0, 0, 0)

    def_style = document.styles.add_style('def', WD_STYLE_TYPE.PARAGRAPH)
    def_style.font.size = Pt(16)
    def_style.font.bold = True
    def_style.font.color.rgb = RGBColor(42, 144, 255)
    def_style.font.name = 'Verdana'

    footer_style = document.styles.add_style('foot', WD_STYLE_TYPE.PARAGRAPH)
    footer_style.font.size = Pt(12)
    footer_style.font.color.rgb = RGBColor(0,0,255)
    footer_style.font.name = 'Verdana'

    logo_style = document.styles.add_style('logo_style', docx.enum.style.WD_STYLE_TYPE.PARAGRAPH)
    logo_style.font.name = 'Verdana'
    logo_style.font.size = docx.shared.Pt(12)
    logo_style.font.color.rgb = docx.shared.RGBColor(0, 0, 0)

    # Get the first section and footer of the document
    section = document.sections[0]
    footer = section.footer

    # Add a paragraph to the footer with the custom style
    p = footer.paragraphs[0]
    p.style = logo_style

    # Add the image to the paragraph with custom position
    image_filename = resume_logo
    image_path = f'/home/aayushi/Desktop/Final_Resume_Project1/Resume_Project/{image_filename}'
    run = p.add_run()
    logo = run.add_picture(image_path, width=docx.shared.Inches(0.4), height=docx.shared.Inches(0.4))

    # Adjust the position of the logo
    p.top_indent = Inches(-50)
    
    
    link_style = document.styles.add_style('link', WD_STYLE_TYPE.PARAGRAPH)
    link_style.font.size = Pt(10)
    link_style.font.name = 'Verdana'

    info_style = document.styles.add_style('info', WD_STYLE_TYPE.PARAGRAPH)
    info_style.font.size = Pt(10)
    info_style.font.name = 'Arial MT'

    heading_style = document.styles.add_style('heading', WD_STYLE_TYPE.PARAGRAPH)
    heading_style.font.name = 'Arial'
    heading_style.base_style = document.styles['Heading 2']
    heading_style.font.color.rgb = RGBColor(0, 0, 0)
    heading_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    list3_style = document.styles.add_style('list3', WD_STYLE_TYPE.PARAGRAPH)
    list3_style.font.name = 'Arial MT'
    list3_style.font.size = Pt(10)
    list3_style.base_style = document.styles['List Bullet']

    time_style = document.styles.add_style('time', WD_STYLE_TYPE.PARAGRAPH)
    time_style.font.name = 'Arial MT'
    time_style.font.size = Pt(10)
    time_style.font.color.rgb = RGBColor(192, 184, 184)

    list1_style = document.styles.add_style('list1', WD_STYLE_TYPE.PARAGRAPH)
    list1_style.font.name = 'Arial MT'
    list1_style.font.size = Pt(10)
    list1_style.font.bold = True
    list1_style.base_style = document.styles['List Bullet']

    detail_head_style = document.styles.add_style('detail_head_style', WD_STYLE_TYPE.PARAGRAPH)
    detail_head_style.font.name = 'Arial MT'
    detail_head_style.font.size = Pt(10)
    detail_head_style.font.bold = True

    table = document.add_table(rows=1, cols=2)
    table.columns[0].width = Inches(4.3)
    table.columns[1].width = Inches(1.7)
    text_cell = table.cell(0, 0)

    


    p1 = text_cell.add_paragraph(f"KANDIDATEPROFILE", style=header_style)
    p1.paragraph_format.space_after = Pt(0)

    p2 = text_cell.add_paragraph(experience.split(";")[0].split(":")[1].strip(), style=def_style)
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)

    # p3 = text_cell.add_paragraph(f"{email1.strip()} | {phone_no.strip()} | {company_name.strip()}", style=link_style)
    p3 = text_cell.add_paragraph(style=link_style)
    p3.add_run(f"{email1.strip()} | {phone_no.strip()} | ").underline = False
    
    run = p3.add_run(f"{company_name.strip()}")
    run.underline = True
    run.font.color.rgb = docx.shared.RGBColor(0x00, 0x00, 0xFF)
    # p3.add_run().font.color.rgb = docx.shared.RGBColor(0x00, 0x00, 0xFF)
    

    # create another run for underlining the company name
    
    p3.paragraph_format.space_before = Pt(0)

    logo_cell = table.cell(0, 1)
    image_filename = resume_logo
   
    image_path = f'/home/aayushi/Desktop/Final_Resume_Project1/Resume_Project/{image_filename}'


    
    logo_cell.add_paragraph().add_run().add_picture(image_path, width=Inches(1.5), height=Inches(0.8))
    # logo_cell.add_paragraph().add_run().add_picture('static/images/logo.jpg', width=Inches(1.5), height=Inches(0.8))
    
    # header.alignment = 0
    # recruit_info.alignment = 0
    # residence = document.add_paragraph(f"\nCompany: {space} {company_name}", style = info_style)
    residence = document.add_paragraph(f"\nResidence: {space} {address}",style = info_style)
    residence.add_run(f"\nBirthyear: {' '*10} {date_of_birth}")



    work_exp = document.add_paragraph("WORK EXPERIENCE\n", style=heading_style)
    work_exp.alignment = 1
    line = work_exp.add_run('_'*65)
    # line.font.color.rgb = RGBColor(0,0,255)

    words = experience.split(";") # split the string into a list of words


    for word in words:
        parts = word.split(":")
        print(parts)
        if len(parts)>2:
            table = document.add_table(rows=1, cols=2)
            table.columns[1].width = Inches(4.3)
            table.columns[0].width = Inches(1.7)
            detail_cell = table.cell(0, 1)
            time_cell = table.cell(0,0)
            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style=detail_head_style)
            for i in range(2,len(parts)):
                detail_cell.add_paragraph(f"{parts[i]}", style=list3_style)
        elif len(parts)==2:
            table = document.add_table(rows=1, cols=2)
            table.columns[1].width = Inches(4.3)
            table.columns[0].width = Inches(1.7)
            detail_cell = table.cell(0, 1)
            time_cell = table.cell(0,0)
            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style = detail_head_style)
        else:
            detail_cell.add_paragraph(f"{parts[0]}", style = list3_style)

    education = document.add_paragraph("EDUCATION\n", style=heading_style)
    education.alignment = 1
    line1 = education.add_run('_'*65)
    # line1.font.color.rgb = RGBColor(0,0,255)
    
    words = educate.split(";") # split the string into a list of words
    table = document.add_table(rows=1, cols=2)
    table.columns[1].width = Inches(4.3)
    table.columns[0].width = Inches(1.7)
    detail_cell = table.cell(0, 1)
    time_cell = table.cell(0,0)
    for word in words:
        parts = word.split(":")
        print(parts)
        if len(parts)>2:
            
            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style=detail_head_style)
            for i in range(2,len(parts)):
                detail_cell.add_paragraph(f"{parts[i]}", style=list3_style)
        elif len(parts)==2:

            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style = detail_head_style)
        else:
            detail_cell.add_paragraph(f"{parts[0]}", style = list3_style)






    skills = document.add_paragraph("SKILLS\n", style=heading_style)
    skills.alignment = 1
    line2 = skills.add_run('_'*65)
    # line2.font.color.rgb = RGBColor(0,0,255)


    words = skill.split(";") # split the string into a list of words
    if len(words)<2:
        words = skill.split(",")
    table = document.add_table(rows=1, cols=2)
    table.columns[1].width = Inches(4.3)
    table.columns[0].width = Inches(1.7)
    detail_cell = table.cell(0, 1)
    time_cell = table.cell(0,0)
    for word in words:
        parts = word.split(":")
        print(parts)
        if len(parts)==2:
            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style = detail_head_style)
        else:
            detail_cell.add_paragraph(f"{parts[0]}", style = list3_style)


    training = document.add_paragraph("TRAINING COURSES\n", style=heading_style)
    training.alignment = 1
    line3 = training.add_run('_'*65)
    # line3.font.color.rgb = RGBColor(0,0,255)

    words = train.split(";") # split the string into a list of words
    for word in words:
        document.add_paragraph(word, style=list1_style)



    skills = document.add_paragraph(style=heading_style)
    skills.alignment = 1
    line4 = skills.add_run('_'*65)
    # line4.font.color.rgb = RGBColor(0,0,255)
    document.add_paragraph("LANGUAGE", style=heading_style )
    words = languages.split(",") # split the string into a list of words
    for word in words:
        document.add_paragraph(word, style=list1_style)
    footer = document.add_paragraph("Created by Diligent Recruitment", style=footer_style )
    footer.alignment = 1
    document.save('resumer.docx')
    
    # Convert Word document to PDF using LibreOffice
    input_path = 'resumer.docx'
    output_path = 'resumer.pdf'
    subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf', '--outdir', '.', input_path])
    os.rename(os.path.splitext(input_path)[0] + '.pdf', output_path)
   
    

  
    
    
    # Save the PDF file
    
    # Read the PDF file
    with open(output_path, 'rb') as pdf_file:
        pdf_reader = PdfReader(pdf_file)
        pdf_writer = PdfWriter()
       
        # Iterate through each page and add page numbers
        for page_number, page in enumerate(pdf_reader.pages, start=1):
            packet = BytesIO()
            can = canvas.Canvas(packet)
            
            page_number_text = f"Page {page_number}"
            can.setFont("Helvetica", 10)
            can.drawString(500, 8, page_number_text) 
        
                # Adjust the position as per your requirement
            can.save()

                # Move to the beginning of the BytesIO stream
            packet.seek(0)
            new_page = PdfReader(packet).pages[0]
            new_page.merge_page(page)
            pdf_writer.add_page(new_page)

        # Write the updated PDF content to a BytesIO object
        output_stream = BytesIO()
        pdf_writer.write(output_stream)
        output_stream.seek(0)
        
    
    # Prepare the response
    response = HttpResponse(output_stream, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="resumer.pdf"'

    return response
        

# pdf_canvas = canvas.Canvas(output_path, pagesize=letter)
    # pdf_canvas.setFont("Helvetica", 9)
    # pdf_canvas.drawString(72, 0.75 * inch, "Page %d" % pdf_canvas.getPageNumber())
    # pdf_canvas.showPage()
    # pdf_canvas.save()


def docx_creater_german(email,phone_number,name,address,date_of_birth,experience,educate,skill,train,languages,company_name,resume_logo,email1,phone_no):
    document = Document()
    section = document.sections[0]
    section.left_margin = Inches(0.95)
    section.right_margin = Inches(0.95)
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    space = " "*7
    
    header_style = document.styles.add_style('NewStyle', WD_STYLE_TYPE.PARAGRAPH)
    header_style.font.name = 'Verdana'
    header_style.font.bold = True
    header_style.font.size = Pt(21.5)
    header_style.font.color.rgb = RGBColor(0, 0, 0)

    def_style = document.styles.add_style('def', WD_STYLE_TYPE.PARAGRAPH)
    def_style.font.size = Pt(16)
    def_style.font.bold = True
    def_style.font.color.rgb = RGBColor(42, 144, 255)
    def_style.font.name = 'Verdana'

    footer_style = document.styles.add_style('foot', WD_STYLE_TYPE.PARAGRAPH)
    footer_style.font.size = Pt(12)
    footer_style.font.color.rgb = RGBColor(0,0,255)
    footer_style.font.name = 'Verdana'

    logo_style = document.styles.add_style('logo_style', docx.enum.style.WD_STYLE_TYPE.PARAGRAPH)
    logo_style.font.name = 'Verdana'
    logo_style.font.size = docx.shared.Pt(12)
    logo_style.font.color.rgb = docx.shared.RGBColor(0, 0, 0)

    # Get the first section and footer of the document
    section = document.sections[0]
    footer = section.footer

    # Add a paragraph to the footer with the custom style
    p = footer.paragraphs[0]
    p.style = logo_style

    # Add the image to the paragraph with custom position
    image_filename = resume_logo
    image_path = f'/home/aayushi/Desktop/Final_Resume_Project1/Resume_Project/{image_filename}'
    run = p.add_run()
    logo = run.add_picture(image_path, width=docx.shared.Inches(0.4), height=docx.shared.Inches(0.4))

    # Adjust the position of the logo to the bottom
    logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    logo.space_before = Pt(2)
    logo.space_after = Pt(5)

    link_style = document.styles.add_style('link', WD_STYLE_TYPE.PARAGRAPH)
    link_style.font.size = Pt(10)
    link_style.font.name = 'Verdana'

    info_style = document.styles.add_style('info', WD_STYLE_TYPE.PARAGRAPH)
    info_style.font.size = Pt(10)
    info_style.font.name = 'Arial MT'

    heading_style = document.styles.add_style('heading', WD_STYLE_TYPE.PARAGRAPH)
    heading_style.font.name = 'Arial'
    heading_style.base_style = document.styles['Heading 2']
    heading_style.font.color.rgb = RGBColor(0, 0, 0)
    heading_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    list3_style = document.styles.add_style('list3', WD_STYLE_TYPE.PARAGRAPH)
    list3_style.font.name = 'Arial MT'
    list3_style.font.size = Pt(10)
    list3_style.base_style = document.styles['List Bullet']

    time_style = document.styles.add_style('time', WD_STYLE_TYPE.PARAGRAPH)
    time_style.font.name = 'Arial MT'
    time_style.font.size = Pt(10)
    time_style.font.color.rgb = RGBColor(192, 184, 184)

    list1_style = document.styles.add_style('list1', WD_STYLE_TYPE.PARAGRAPH)
    list1_style.font.name = 'Arial MT'
    list1_style.font.size = Pt(10)
    list1_style.font.bold = True
    list1_style.base_style = document.styles['List Bullet']

    
    detail_head_style = document.styles.add_style('detail_head_style', WD_STYLE_TYPE.PARAGRAPH)
    detail_head_style.font.name = 'Arial MT'
    detail_head_style.font.size = Pt(10)
    detail_head_style.font.bold = True

    table = document.add_table(rows=1, cols=2)
    table.columns[0].width = Inches(4.3)
    table.columns[1].width = Inches(1.7)
    text_cell = table.cell(0, 0)

    p1 = text_cell.add_paragraph(f"KANDIDATEPROFILE", style=header_style)
    p1.paragraph_format.space_after = Pt(0)

    p2 = text_cell.add_paragraph(experience.split(";")[0].split(":")[1].strip(), style=def_style)
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)

    # p3 = text_cell.add_paragraph(f"{email1.strip()} | {phone_no.strip()} | {company_name.strip()}", style=link_style)
    p3 = text_cell.add_paragraph(style=link_style)
    p3.add_run(f"{email1.strip()} | {phone_no.strip()} | ").underline = False
    
    run = p3.add_run(f"{company_name.strip()}")
    run.underline = True
    run.font.color.rgb = docx.shared.RGBColor(0x00, 0x00, 0xFF)
    # p3.add_run().font.color.rgb = docx.shared.RGBColor(0x00, 0x00, 0xFF)
    

    # create another run for underlining the company name
    
    p3.paragraph_format.space_before = Pt(0)

    # if len(name.strip())>15:
    #     header = document.add_paragraph(f"{name.strip()}{' '*4}", style=header_style)
    # else:
    # text_cell.add_paragraph(f"{name.strip()}", style=header_style)
    # # run = header.add_run()
    # # text_cell.add_picture('static/images/logo.jpg', width=Inches(1.5), height=Inches(0.8))

    # text_cell.add_paragraph(experience.split(";")[0].split(":")[1].strip(), style = def_style)
    # text_cell.add_paragraph(f"{email.strip()} | {phone_number.strip()} | www.diligentgermany.de", style=link_style)

    logo_cell = table.cell(0, 1)
    image_filename = resume_logo
   
    image_path = f'/home/aayushi/Desktop/Final_Resume_Project1/Resume_Project/{image_filename}'


    
    logo_cell.add_paragraph().add_run().add_picture(image_path, width=Inches(1.5), height=Inches(0.8))
    # logo_cell.add_paragraph().add_run().add_picture('static/images/logo.jpg', width=Inches(1.5), height=Inches(0.8))
    
    # header.alignment = 0
    # recruit_info.alignment = 0

    residence = document.add_paragraph(f"\nResidenz: {space} {address}", style = info_style)
    residence.add_run(f"\nGeburtsjahr: {' '*10} {date_of_birth}")



    work_exp = document.add_paragraph("ARBEITSERFAHRUNG\n", style=heading_style)
    work_exp.alignment = 1
    line = work_exp.add_run('_'*65)
    line.font.color.rgb = RGBColor(0,0,255)

    words = experience.split(";") # split the string into a list of words


    for word in words:
        parts = word.split(":")
        print(parts)
        if len(parts)>2:
            table = document.add_table(rows=1, cols=2)
            table.columns[1].width = Inches(4.3)
            table.columns[0].width = Inches(1.7)
            detail_cell = table.cell(0, 1)
            time_cell = table.cell(0,0)
            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style=detail_head_style)
            for i in range(2,len(parts)):
                detail_cell.add_paragraph(f"{parts[i]}", style=list3_style)
        elif len(parts)==2:
            table = document.add_table(rows=1, cols=2)
            table.columns[1].width = Inches(4.3)
            table.columns[0].width = Inches(1.7)
            detail_cell = table.cell(0, 1)
            time_cell = table.cell(0,0)
            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style = detail_head_style)
        else:
            detail_cell.add_paragraph(f"{parts[0]}", style = list3_style)

    education = document.add_paragraph("AUSBILDUNG\n", style=heading_style)
    education.alignment = 0
    line1 = education.add_run('_'*65)
    # line1.font.color.rgb = RGBColor(0,0,255)
    
    words = educate.split(";") # split the string into a list of words
    table = document.add_table(rows=1, cols=2)
    table.columns[1].width = Inches(4.3)
    table.columns[0].width = Inches(1.7)
    detail_cell = table.cell(0, 1)
    time_cell = table.cell(0,0)
    for word in words:
        parts = word.split(":")
        print(parts)
        if len(parts)>2:
            
            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style=detail_head_style)
            for i in range(2,len(parts)):
                detail_cell.add_paragraph(f"{parts[i]}", style=list3_style)
        elif len(parts)==2:

            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style = detail_head_style)
        else:
            detail_cell.add_paragraph(f"{parts[0]}", style = list3_style)

# add education 2
    # period_education_2 = "Period_education_2"
    # education_2_heading = educate
    # education_2_description = educate
    # document.add_paragraph(f"{period_education_2}{space} education_2", style=def_style)
    # document.add_paragraph(f"{education_2_description}", style=list3_style)




    skills = document.add_paragraph("FÄHIGKEITEN\n", style=heading_style)
    skills.alignment = 0
    line2 = skills.add_run('_'*65)
    # line2.font.color.rgb = RGBColor(0,0,255)


    words = skill.split(";") # split the string into a list of words
    if len(words)<2:
        words = skill.split(",")
    table = document.add_table(rows=1, cols=2)
    table.columns[1].width = Inches(4.3)
    table.columns[0].width = Inches(1.7)
    detail_cell = table.cell(0, 1)
    time_cell = table.cell(0,0)
    for word in words:
        parts = word.split(":")
        print(parts)
        if len(parts)==2:
            time_cell.add_paragraph(parts[0], style=time_style)
            detail_cell.add_paragraph(f"{parts[1]}", style = detail_head_style)
        else:
            detail_cell.add_paragraph(f"{parts[0]}", style = list3_style)


    training = document.add_paragraph("TRAININGSKURSE\n", style=heading_style)
    training.alignment = 0
    line3 = training.add_run('_'*65)
    # line3.font.color.rgb = RGBColor(0,0,255)

    words = train.split(";") # split the string into a list of words
    for word in words:
        document.add_paragraph(word, style=list1_style)


    # period_education_2 = "Period_education_2"
    # education_2_description = "Training_describtion_1 (Microsoft Office 2013 (Word, Excel, PowerPoint))"
    # document.add_paragraph(period_education_2, style=list1_style)
    # document.add_paragraph(education_2_description, style=def_style)

    skills = document.add_paragraph(style=heading_style)
    skills.alignment = 0
    line4 = skills.add_run('_'*65)
    # line4.font.color.rgb = RGBColor(0,0,255)


    document.add_paragraph("SPRACHE", style=heading_style )


    words = languages.split(",") # split the string into a list of words
    for word in words:
        document.add_paragraph(word, style=list1_style)

    footer = document.add_paragraph("Erstellt von Diligent Recruitment", style=footer_style )
    footer.alignment = 1


    document.save('resumer.docx')
    
    # Convert Word document to PDF using LibreOffice
    input_path = 'resumer.docx'
    output_path = 'resumer.pdf'
    subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf', '--outdir', '.', input_path])
    os.rename(os.path.splitext(input_path)[0] + '.pdf', output_path)
   
   
    # Save the PDF file
    
    # Read the PDF file
    with open(output_path, 'rb') as pdf_file:
        pdf_reader = PdfReader(pdf_file)
        pdf_writer = PdfWriter()
       
        # Iterate through each page and add page numbers
        for page_number, page in enumerate(pdf_reader.pages, start=1):
            packet = BytesIO()
            can = canvas.Canvas(packet)
            
            page_number_text = f"Page {page_number}"
            can.setFont("Helvetica", 10)
            can.drawString(500, 8, page_number_text) 
        
                # Adjust the position as per your requirement
            can.save()

                # Move to the beginning of the BytesIO stream
            packet.seek(0)
            new_page = PdfReader(packet).pages[0]
            new_page.merge_page(page)
            pdf_writer.add_page(new_page)

        # Write the updated PDF content to a BytesIO object
        output_stream = BytesIO()
        pdf_writer.write(output_stream)
        output_stream.seek(0)
        
    
    # Prepare the response
    response = HttpResponse(output_stream, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="resumer.pdf"'

    return response

    # open the document file as binary data
    # with open('resumer.docx', 'rb') as doc_file:
    #     doc_content = doc_file.read()
        
    # # create a file-like object from the binary data
    # doc_stream = io.BytesIO(doc_content)
    
    # # create a response object with the file-like object as its content
    # response = FileResponse(doc_stream, as_attachment=True, filename='resumer.docx')
    
    # return response


#     from reportlab.pdfgen import canvas
# def createmultipage():
#     c = canvas.Canvas("resumer.pdf")
#     for i in range(5):
#        page_num = c.getPageNumber()
#        text = "This is page %s" % page_num
#        c.drawString(100,50, text)
#        c.showPage()
#     c.save()

# if __name__ == "__main__":
#     createmultipage()
