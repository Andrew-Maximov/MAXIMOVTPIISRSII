import re
import xml.etree.ElementTree as ET
from src.Types import DataType
from src.DataReader import DataReader


class XmlDataReader(DataReader):

    def __init__(self) -> None:
        self.students: DataType = {}

    def read(self, path: str) -> DataType:
        with open(path, encoding="utf-8") as file:
            raw_xml = file.read()

        sanitized_xml = self._sanitize_tags(raw_xml)
        root = ET.fromstring(sanitized_xml)

        for student_node in root:
            student_name = student_node.tag.replace("_", " ").strip()
            self.students[student_name] = []
            for subject_node in student_node:
                subj = subject_node.tag.replace("_", " ").strip()
                score = int((subject_node.text or "0").strip())
                self.students[student_name].append((subj, score))

        return self.students

    @staticmethod
    def _sanitize_tags(xml_content: str) -> str:
        def replace_spaces(match: re.Match) -> str:
            tag_body = match.group(1)
            if tag_body.startswith("?") or tag_body.startswith("!"):
                return f"<{tag_body}>"
            return f"<{tag_body.replace(' ', '_')}>"

        return re.sub(r"<([^>]+)>", replace_spaces, xml_content)
