import pandas as pd
from dataclasses import dataclass

@dataclass
class answer_data:

    def __init__(self, question, answer, relateddocs, filetype, documents : bool):
        self.question = question
        self.answer = answer
        self.relateddocs = relateddocs
        self.df = self.make_dataframe(question, answer, relateddocs, filetype, documents)
    
    def make_dataframe(self, question, answer, relateddocs, filetype, documents : bool):
        """
        Formatting the answer.
        """
        df = pd.DataFrame()
        if documents:
            idx = 0
            for item in relateddocs:
                dict = {"question": question, "answer": answer}
                for key, value in item.metadata.items():
                    if value:
                        dict[key]=value
                df_meta = pd.DataFrame(dict, index = [idx])
                df = pd.concat([df, df_meta])
                idx+=1
        else:
            pd.DataFrame({"question": question, "answer": answer}, index=[0])
        if filetype == "json":
            df = df.to_json(force_ascii=False)
        if filetype == "csv":
            df = df.to_csv(encoding="utf-8")
        if filetype == "xml":
            df = df.to_xml(encoding="utf-8")
        if filetype == "dict":
            df = df.to_dict()
        return df
