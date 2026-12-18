// Independent fixed-row search. No dependence on the Python generator.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
using namespace std;
struct Seed {
    int n, slope;
    array<int,6> shifts;
    int B[23][6]{}, C[23][6]{};
    uint64_t count[6]{}, nodes=0;
    void go(int a,unsigned b,unsigned c,int first,bool mixed) {
        ++nodes;
        if(a==n){
            assert(!mixed);
            ++count[first];
            return;
        }
        for(int j=0;j<6;j++) {
            unsigned bit=1u<<B[a][j], mask=1u<<C[a][j];
            if(!(b&bit) && !(c&mask))
                go(a+1,b|bit,c|mask,a?first:j,mixed || (a && first!=j));
        }
    }
    void run(){
        for(int a=0;a<n;a++)for(int j=0;j<6;j++) {
            B[a][j]=(slope*a+shifts[j])%n;
            C[a][j]=(2*n-a-B[a][j])%n;
        }
        go(0,0,0,0,false);
        cout<<n<<": fixed-order nodes "<<nodes<<"; per initial shift";
        for(auto w:count) {assert(w==1); cout<<" "<<w;}
        cout<<endl;
    }
};
int main(){
    Seed{13,2,{0,1,2,4,5,8}}.run();
    Seed{19,3,{0,1,3,12,14,15}}.run();
    Seed{23,2,{0,1,2,9,10,11}}.run();
}
