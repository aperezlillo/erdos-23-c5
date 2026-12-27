// Alternate verification of the upper bound. C++17, no external libraries.
// Edges of the weighted quotient, direct offset enumeration, adaptive boxes.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using V = array<int,5>;
using Costs = array<int,40>;
long long finite_leaves=0, tail_leaves=0, orthants=0;
int profiles[3]={};

bool canonical(V a){
    for(int dir : {1,4}) for(int base=0;base<5;base++){
        V b;
        for(int i=0;i<5;i++) b[i]=a[(base+i*dir)%5];
        if(b<a) return false;
    }
    return true;
}
int least(V a){
    int q=a[4]+a[0];
    for(int i=1;i<5;i++) q=min(q,a[i-1]+a[i]);
    return q;
}
V shift(V a,int m){ for(int &v:a) v+=m; return a; }
int target(int m,int r){
    if(r==2 && m>=2) return m*m+1;
    return r<3 ? m*m : m*(m+1);
}

// Two cells per class, plain and linked to the apex. Apex colour fixed to 0.
// Enumerate five defect edges, both orientations and four possible flips.
struct Cut { int base; vector<pair<int,int>> agreements; };
array<Cut,40> cuts;
void init(){
    int j=0;
    for(int b=0;b<5;b++) for(int orientation:{0,1}) for(int flips=0;flips<4;flips++){
        Cut &c=cuts[j++];
        c.base=b;
        int colour[11]={};
        for(int i=0;i<5;i++){
            int u=(b+i)%5;
            colour[u]=orientation ^ (i==2 || i==4);
            colour[u+5]=colour[u] ^ ((flips>>i)&1);
        }
        auto edge=[&](int u,int v){
            if(colour[u]==colour[v]) c.agreements.emplace_back(u,v);
        };
        for(int i=0;i<5;i++){
            int l=(i+1)%5;
            edge(i,l); edge(i+5,l); edge(i,l+5); edge(i+5,10);
        }
    }
}
int cost(int j,V n,V s,int bound){
    int weight[11];
    weight[10]=1;
    for(int i=0;i<5;i++){ weight[i]=n[i]-s[i]; weight[i+5]=s[i]; }
    int v=-bound;
    for(auto [a,b]:cuts[j].agreements) v+=weight[a]*weight[b];
    return v;
}

// On tight profiles compute all mixed terms by exact differencing.
// Anchor at m=12, as the residual for each tight rotation is independent of m.
void tight(V a,int r){
    auto f=[&](int j,V s){ return cost(j,shift(a,12),s,target(12,r)); };
    for(int code=0;code<7776;code++){
        V s;
        vector<int> free;
        int z=code;
        for(int i=0;i<5;i++,z/=6) if((s[i]=z%6)==5) free.push_back(i);
        vector<vector<int>> polys;
        bool ok=false;
        for(int j=0;j<40;j++){
            int b=cuts[j].base;
            if(a[b]+a[(b+1)%5]!=least(a)) continue;
            vector<int> p={f(j,s)};
            for(int i:free){
                V x=s; x[i]++;
                p.push_back(f(j,x)-p[0]);
                for(int l:free) if(l<i){
                    V y=s; y[l]++;
                    V w=x; w[l]++;
                    p.push_back(f(j,w)-f(j,x)-f(j,y)+p[0]);
                }
            }
            if(*max_element(p.begin(),p.end())<=0){ok=true;break;}
            for(const auto &q:polys){
                bool pair_ok=p[0]+q[0]<=1;
                for(size_t t=1;t<p.size();t++) if(p[t]+q[t]>0) pair_ok=false;
                if(pair_ok){ok=true;break;}
            }
            if(ok) break;
            polys.push_back(p);
        }
        if(!ok) throw runtime_error("uncovered orthant");
        orthants++;
    }
}

// Endpoints affine in t. A finite check uses step zero.
// At fixed t, each cost is separately affine in the five linked counts.
struct Band { int lo,hi,dl,dh; };
using Grid = array<vector<Band>,5>;
void cover(const Grid &g,V l,V h,V a,int r,int m,int step){
    int axis=0;
    for(int i=1;i<5;i++) if(h[i]-l[i]>h[axis]-l[axis]) axis=i;
    for(int j=0;j<40;j++){
        bool valid=true;
        for(int mask=0;mask<32 && valid;mask++){
            int p[3]={};
            for(int t=0;t<=(step?2:0);t++){
                V s;
                for(int i=0;i<5;i++){
                    const Band &x=g[i][l[i]], &y=g[i][h[i]];
                    s[i]=(mask>>i)&1 ? y.hi+y.dh*t : x.lo+x.dl*t;
                }
                int M=m+step*t;
                p[t]=cost(j,shift(a,M),s,target(M,r));
                if(p[t]>0){ valid=false; break; }
            }
            if(step && (p[1]>p[0] || p[2]-p[1]>p[1]-p[0])) valid=false;
        }
        if(valid){ (step?tail_leaves:finite_leaves)++; return; }
    }
    if(l[axis]==h[axis]) throw runtime_error("uncovered box");
    int mid=(l[axis]+h[axis])/2;
    V lower=h,upper=l;
    lower[axis]=mid; upper[axis]=mid+1;
    cover(g,l,lower,a,r,m,step); cover(g,upper,h,a,r,m,step);
}
void boxes(V a,int r,int m,int step){
    Grid g;
    V last;
    for(int i=0;i<5;i++){
        int n=m+a[i];
        if(n<0) return;
        auto &v=g[i];
        if(step==0){
            for(int j=0;j<=n;j++) v.push_back({j,j,0,0});
        }else{
            for(int j=0;j<6;j++) v.push_back({j,j,0,0});
            v.push_back({6,m/2,0,1});
            v.push_back({m/2+1,m-7,1,2});
            for(int j=m-6;j<=n;j++) v.push_back({j,j,2,2});
        }
        if(v.front().lo!=0 || v.back().hi!=n || v.back().dh!=step)
            throw runtime_error("bad range");
        for(size_t j=0;j<v.size();j++){
            auto b=v[j];
            if(b.lo>b.hi || b.dl>b.dh || (j && (v[j-1].hi+1!=b.lo || v[j-1].dh!=b.dl)))
                throw runtime_error("gap");
        }
        last[i]=int(v.size())-1;
    }
    cover(g,V{},last,a,r,m,step);
}
int main(){
    init();
    for(int r=0;r<=4;r++){
        // Direct enumeration of class sizes at small orders, including N=7.
        for(int m=1;m<=4;m++){
            int sum=5*m+r-1;
            for(int i=0;i<=sum;i++) for(int j=0;j<=sum-i;j++)
            for(int k=0;k<=sum-i-j;k++) for(int l=0;l<=sum-i-j-k;l++){
                V n={i,j,k,l,sum-i-j-k-l};
                if(canonical(n)) boxes(shift(n,-m),r,m,0);
            }
        }
        // For k<=2 every offset lies in [-7,5] by the pair-sum bounds.
        for(int i=-7;i<=5;i++) for(int j=-7;j<=5;j++)
        for(int u=-7;u<=5;u++) for(int v=-7;v<=5;v++){
            V a={i,j,u,v,r-1-i-j-u-v};
            int k=int(r>=3)-least(a);
            if(k>2 || !canonical(a)) continue;
            if(k<0 || a[4]<-7 || a[4]>5) throw runtime_error("offset");
            profiles[k]++;
            if(k==0) tight(a,r);
            else{
                for(int m=5;m<16;m++) boxes(a,r,m,0);
                for(int M:{16,17}) boxes(a,r,M,2);
            }
        }
    }
    cout<<"Profiles "<<profiles[0]<<" "<<profiles[1]<<" "<<profiles[2]
        <<"\nOrthants "<<orthants<<"\nFinite leaves "<<finite_leaves
        <<"\nTail leaves "<<tail_leaves<<"\n";
}
