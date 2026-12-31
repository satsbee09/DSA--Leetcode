class Solution {
public:
    string largestNumber(vector<int>& nums) {
        vector<string>temp;
        for(auto it:nums){
            string s=to_string(it);
            temp.push_back(s);
        }
        sort(temp.begin(),temp.end(),[](const string& a,const string& b){
            return a+b>b+a;
        });
        if(temp[0]=="0"){
            return "0";
        }
        string s="";
         for(auto it:temp){
           s=s+it;
         }
         return s;
    }
};