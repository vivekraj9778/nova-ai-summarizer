from flask import Flask,render_template,request,send_file
from summarizer.model import summarize_text

from werkzeug.utils import secure_filename

import PyPDF2
import docx
import os



app = Flask(__name__)


UPLOAD_FOLDER="uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)



def extract_text(path):

    text=""


    if path.endswith(".txt"):

        with open(
            path,
            encoding="utf-8"
        ) as f:

            text=f.read()



    elif path.endswith(".pdf"):


        pdf=open(path,"rb")

        reader=PyPDF2.PdfReader(pdf)


        for page in reader.pages:

            text += page.extract_text() or ""




    elif path.endswith(".docx"):


        doc=docx.Document(path)


        for p in doc.paragraphs:

            text += p.text



    return text





summary_data=""



@app.route("/",methods=["GET","POST"])

def home():

    global summary_data


    summary=""

    message=""



    if request.method=="POST":


        text=request.form.get("text")


        mode=request.form.get(
            "mode"
        )


        file=request.files.get(
            "file"
        )



        if file and file.filename:


            filename=secure_filename(
                file.filename
            )


            path=os.path.join(
                UPLOAD_FOLDER,
                filename
            )


            file.save(path)


            text=extract_text(path)



        if text:


            message="🤖 Nova is thinking..."


            summary=summarize_text(
                text,
                mode
            )


            summary_data=summary


            message="✨ Summary Ready!"



    return render_template(
        "index.html",
        summary=summary,
        message=message
    )





@app.route("/download")

def download():


    with open(
        "summary.txt",
        "w",
        encoding="utf8"
    ) as f:

        f.write(summary_data)



    return send_file(
        "summary.txt",
        as_attachment=True
    )





if __name__=="__main__":

    app.run(
        debug=True
    )