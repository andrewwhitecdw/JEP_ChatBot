// Regression test for the buffers vector resize bug in prepareBuffer().
#include <vector>
#include <cassert>
#include <cstddef>

int main()
{
    const int nbBindings = 11;
    std::vector<void*> buffers;

    buffers.clear();
    buffers.resize(nbBindings);
    assert(buffers.size() == static_cast<size_t>(nbBindings));

    for (int i = 0; i < nbBindings; ++i) buffers[i] = nullptr;
    return 0;
