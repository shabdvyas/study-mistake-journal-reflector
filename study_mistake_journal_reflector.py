"""Log exam mistakes by type and surface patterns with corrective actions."""
from collections import Counter,defaultdict
ACTIONS={"concept":"Re-learn topic + 10 targeted questions","careless":"Slow final 5-min check; underline units",
"time":"Timed drills; skip-and-return strategy","reading":"Circle command words before solving"}
class MistakeJournal:
    def __init__(self): self.entries=[]
    def add(self,subject,topic,kind,marks_lost): self.entries.append({"subject":subject,"topic":topic,"kind":kind,"marks":marks_lost})
    def patterns(self):
        by_kind=Counter(e["kind"] for e in self.entries); by_subject=defaultdict(int)
        for e in self.entries: by_subject[e["subject"]]+=e["marks"]
        return by_kind,dict(by_subject)
    def report(self):
        by_kind,by_subject=self.patterns()
        print("Mistakes by type:",dict(by_kind)); print("Marks lost by subject:",by_subject)
        print(f"Total marks lost: {sum(e['marks'] for e in self.entries)}")
        for kind,count in by_kind.most_common(): print(f" {kind} x{count} -> {ACTIONS.get(kind,'Review')}")
def main():
    j=MistakeJournal()
    for row in [("Maths","Trigonometry","concept",4),("Maths","Algebra","careless",2),("Physics","Optics","concept",3),
                ("Physics","Units","careless",1),("English","Comprehension","reading",3),("Maths","Geometry","time",5),
                ("Chemistry","Equations","careless",2)]:
        j.add(*row)
    j.report()
if __name__=="__main__": main()
