class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        
        emails = []
        email_to_name = {}
        for data in accounts:
            name , mails = data[0] , data[1:]
            emails += mails
            for mail in mails:
                email_to_name[mail] = name

        

        class Dsu():

            def __init__(self,parent):
                self.parent = parent
            
            def find(self,x):

                if self.parent[x] != x:
                    self.parent[x] = self.find(self.parent[x])
                return self.parent[x]

            def merge(self,x,y):
                x_parent = self.find(x)
                y_parent = self.find(y)

                if x_parent == y_parent:
                    return 
                
                self.parent[x_parent] = y_parent
        emails = set(emails)
        parent = {email:email for email in emails}
        dsu = Dsu(parent)

        for data in accounts:
            name , first_mail  , remaining_mails = data[0] , data[1] , data[2:]

            for mail in remaining_mails:
                dsu.merge(first_mail , mail )
        
        grouped_mails = defaultdict(list)

        for mail in emails:
            parent_mail = dsu.find(mail)
            grouped_mails[parent_mail].append(mail)
        
        # print(grouped_mails)
        ans = [] 
        for key in grouped_mails:
            ans.append([email_to_name[key] ]+ sorted(grouped_mails[key]) )
        
        return ans
             
