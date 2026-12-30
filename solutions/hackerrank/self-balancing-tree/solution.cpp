/* Node is defined as :
typedef struct node
{
    int val;
    struct node* left;
    struct node* right;
    int ht;
} node; */


node * insert(node * root,int val)
{
    if (!root) return new node{val,nullptr,nullptr,0};
    auto h=[](node* p){return p?p->ht:-1;};
    auto fix=[&](node* p){
        int a=h(p->left),b=h(p->right);
        p->ht=1+(a>b?a:b);
    };
    auto rotate=[&](node* p,bool right){
        node* q=right?p->left:p->right;
        if(right){p->left=q->right;q->right=p;}
        else{p->right=q->left;q->left=p;}
        fix(p);fix(q);return q;
    };
    if(val<root->val) root->left=insert(root->left,val);
    else root->right=insert(root->right,val);
    fix(root);
    int diff=h(root->left)-h(root->right);
    if(diff>1){
        if(val>root->left->val) root->left=rotate(root->left,false);
        return rotate(root,true);
    }
    if(diff< -1){
        if(val<root->right->val) root->right=rotate(root->right,true);
        return rotate(root,false);
    }
    return root;


}
