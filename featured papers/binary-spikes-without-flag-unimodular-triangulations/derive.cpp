// Derive a resolution refutation of a DIMACS formula. The Python verifier
// regenerates the formula separately and checks every referenced premise.
// Usage: derive < case.cnf > case.proof
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <queue>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Clause = std::vector<int>;
using IndexList = std::vector<int>;

void write_integer(unsigned value) {
    while (value >= 128) {
        std::cout.put(static_cast<char>((value & 127) | 128));
        value >>= 7;
    }
    std::cout.put(static_cast<char>(value));
}

void record(const IndexList& proof) {
    write_integer(proof.size());
    int last = 0;
    for (int id : proof) {
        int diff = id - last;
        write_integer(diff >= 0 ? 2 * diff : -2 * diff - 1);
        last = id;
    }
}

class Search {
    std::vector<Clause> db{Clause{}};
    std::vector<IndexList> watches;
    std::vector<int> values, levels, reasons, saved;
    std::vector<double> scores;
    std::vector<char> marked;
    std::priority_queue<std::pair<double,int>> priority;
    std::vector<int> trail, start;
    std::size_t next = 0;
    double increment = 1;

    IndexList& watch(int lit) { return watches[2 * std::abs(lit) + (lit < 0)]; }
    int value(int lit) const { return lit > 0 ? values[lit] : -values[-lit]; }

    void push(int lit, int reason) {
        int v = std::abs(lit);
        values[v] = lit > 0 ? 1 : -1;
        levels[v] = start.size();
        reasons[v] = reason;
        saved[v] = lit;
        trail.push_back(lit);
    }

    void undo(int level) {
        if (level >= static_cast<int>(start.size())) return;
        next = start[level];
        while (trail.size() > next) {
            int v = std::abs(trail.back());
            trail.pop_back();
            values[v] = 0;
            priority.emplace(scores[v],v);
        }
        start.resize(level);
    }

    int propagate() {
        while (next < trail.size()) {
            int false_lit = -trail[next++];
            auto& ids = watch(false_lit);
            for (std::size_t k = 0; k < ids.size();) {
                int id = ids[k];
                auto& row = db[id];
                if (row[0] == false_lit) std::swap(row[0], row[1]);
                if (value(row[0]) > 0) { ++k; continue; }
                std::size_t j = 2;
                while (j < row.size() && value(row[j]) < 0) ++j;
                if (j < row.size()) {
                    std::swap(row[1], row[j]);
                    watch(row[1]).push_back(id);
                    ids[k] = ids.back();
                    ids.pop_back();
                } else {
                    if (value(row[0]) < 0) return id;
                    push(row[0],id);
                    ++k;
                }
            }
        }
        return 0;
    }

    void bump(int v) {
        scores[v] += increment;
        if (scores[v] > 1e100) {
            for (double& s : scores) s *= 1e-100;
            increment *= 1e-100;
            priority = {};
            for (int i = 1; i < (int)scores.size(); ++i)
                if (!values[i]) priority.emplace(scores[i],i);
        }
    }

    // Resolve the most recently falsified literal at the current decision
    // level until the resolvent is asserting, or empty at level zero.
    bool learn(int conflict) {
        IndexList chain;
        Clause learned;
        int level = start.size(), pending = 0, pivot = 0;
        int pos = trail.size(), id = conflict;
        int back = 0;
        while (true) {
            if (!id) throw std::runtime_error("missing reason");
            chain.push_back(id);
            for (int lit : db[id]) {
                int v = std::abs(lit);
                if (v == pivot || marked[v]) continue;
                marked[v] = 1;
                bump(v);
                if (levels[v] == level) ++pending;
                else {
                    back = std::max(back, levels[v]);
                    learned.push_back(lit);
                }
            }
            if (!pending) {
                if (level || !learned.empty()) throw std::runtime_error("bad conflict");
                record(chain);
                return false;
            }
            while (pos && !marked[std::abs(trail[pos-1])]) --pos;
            if (!pos) throw std::runtime_error("missing pivot");
            int lit = trail[--pos];
            pivot = std::abs(lit);
            marked[pivot] = 0;
            --pending;
            if (level && !pending) {
                learned.insert(learned.begin(),-lit);
                break;
            }
            id = reasons[pivot];
        }
        for (int x : learned) marked[std::abs(x)] = 0;
        if (learned.size() > 1) {
            auto high = std::find_if(learned.begin()+1, learned.end(),
                [&](int x){return levels[std::abs(x)] == back;});
            std::iter_swap(learned.begin()+1, high);
        }
        record(chain);
        undo(back);
        int literal = learned[0];
        add(std::move(learned));
        push(literal,db.size()-1);
        increment /= 0.95;
        return true;
    }

public:
    explicit Search(int n) : watches(2*n+2), values(n+1), levels(n+1),
        reasons(n+1), saved(n+1), scores(n+1), marked(n+1) {
        for (int v = 1; v <= n; ++v) {
            saved[v] = -v;
            priority.emplace(0,v);
        }
    }

    void add(Clause row) {
        if (row.size() >= 2) {
            watch(row[0]).push_back(db.size());
            watch(row[1]).push_back(db.size());
        }
        db.push_back(std::move(row));
    }

    void run() {
        for (int i = 1; i < (int)db.size(); ++i) {
            if (db[i].empty()) { record({i}); return; }
            if (db[i].size() != 1) continue;
            int x = db[i][0];
            if (value(x) < 0) { record({i,reasons[std::abs(x)]}); return; }
            if (!value(x)) push(x,i);
        }
        int count = 0, restart = 128;
        while (true) {
            int conflict = propagate();
            if (conflict) {
                ++count;
                if (!learn(conflict)) {
                    std::cerr << count << " resolution chains\n";
                    return;
                }
                if (count == restart) { undo(0); restart += 128; }
                continue;
            }
            while (!priority.empty()) {
                auto [score,v] = priority.top();
                if (!values[v] && scores[v] == score) break;
                priority.pop();
            }
            if (priority.empty()) throw std::runtime_error("satisfying assignment");
            int v = priority.top().second;
            priority.pop();
            start.push_back(trail.size());
            push(saved[v],0);
        }
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::string p,cnf;
    int n,m;
    if (!(std::cin>>p>>cnf>>n>>m) || p!="p" || cnf!="cnf") return 2;
    Search search(n);
    for (int i=0; i<m; ++i) {
        Clause row;
        int x;
        while (std::cin>>x && x) row.push_back(x);
        if (!std::cin) return 2;
        search.add(std::move(row));
    }
    search.run();
    return std::cout ? 0 : 1;
}
