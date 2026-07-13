import os
import xml.etree.ElementTree as ET

def load_medquad(dataset_path):
    qa_pairs = []

    # Walk through all folders
    for root, dirs, files in os.walk(dataset_path):
        for file in files:
            if file.endswith(".xml"):
                file_path = os.path.join(root, file)

                print("Reading:", file_path)

                try:
                    tree = ET.parse(file_path)
                    xml_root = tree.getroot()

                    qapairs = xml_root.find("QAPairs")

                    if qapairs is not None:
                        for qa in qapairs.findall("QAPair"):

                            question = qa.findtext("Question")
                            answer = qa.findtext("Answer")

                            if question and answer:
                                qa_pairs.append({
                                    "question": question.strip(),
                                    "answer": answer.strip()
                                })

                except Exception as e:
                    print("Error:", e)

    return qa_pairs


if __name__ == "__main__":

    dataset_path = "MedQuAD"

    data = load_medquad(dataset_path)

    print("\nTotal QA Pairs:", len(data))

    if len(data) > 0:
        print("\nFirst Question:")
        print(data[0]["question"])
        print("\nFirst Answer:")
        print(data[0]["answer"][:300])