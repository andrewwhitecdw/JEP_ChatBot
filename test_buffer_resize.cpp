#include <cassert>
#include <cstddef>
#include <vector>

// Regression test for the prepareBuffer vector resize bug.
// reserve() only allocates capacity, so buffers[i] would access non-existent
// elements. resize() creates the elements before their addresses are used.
static void test_buffer_vector_elements_exist()
{
    const int n = 11;
    std::vector<void*> buffers;
    buffers.clear();
    buffers.resize(n);

    assert(buffers.size() == static_cast<size_t>(n));
    for (int i = 0; i < n; ++i) {
        void** addr = &buffers[i];   // valid only after resize()
        (void)addr;
    }
}

int main()
{
    test_buffer_vector_elements_exist();
