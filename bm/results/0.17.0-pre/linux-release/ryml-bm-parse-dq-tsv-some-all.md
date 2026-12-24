## parse benchmark: dq-tsv-some

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-tsv-some-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-tsv-some-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-tsv-some

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-tsv-some-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-tsv-some-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-tsv-some: MB/s](./ryml-bm-parse-dq-tsv-some-all-mega_bytes_per_second.png)](./ryml-bm-parse-dq-tsv-some-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-tsv-some: CPU time](./ryml-bm-parse-dq-tsv-some-all-cpu_time_ms.png)](./ryml-bm-parse-dq-tsv-some-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: dq-tsv-some                                                |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  505.56 |  20.06x | 1906.19% |          5.22 |       0.05x |     -95.02% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  243.91 |   9.68x |  867.91% |         10.81 |       0.10x |     -89.67% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  492.59 |  19.55x | 1854.74% |          5.35 |       0.05x |     -94.88% |
| ryml_yaml_ievt_resize_inplace_reuse              |  192.74 |   7.65x |  664.83% |         13.68 |       0.13x |     -86.93% |
| ryml_yaml_ievt_resize_inplace_reserve            |  195.15 |   7.74x |  674.40% |         13.51 |       0.13x |     -87.09% |
| ryml_yaml_ievt_resize_inplace                    |   99.47 |   3.95x |  294.74% |         26.51 |       0.25x |     -74.67% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  525.34 |  20.85x | 1984.70% |          5.02 |       0.05x |     -95.20% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  180.04 |   7.14x |  614.46% |         14.65 |       0.14x |     -86.00% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  534.60 |  21.21x | 2021.44% |          4.93 |       0.05x |     -95.29% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  190.97 |   7.58x |  657.80% |         13.81 |       0.13x |     -86.80% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  187.85 |   7.45x |  645.46% |         14.04 |       0.13x |     -86.59% |
| ryml_yaml_ievt_noresize_inplace                  |   94.61 |   3.75x |  275.43% |         27.87 |       0.27x |     -73.36% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  531.17 |  21.08x | 2007.84% |          4.96 |       0.05x |     -95.26% |
| ryml_yaml_tree_inplace_nofilter                  |  526.45 |  20.89x | 1989.10% |          5.01 |       0.05x |     -95.21% |
| ryml_yaml_tree_inplace_reuse_reserve             |  208.35 |   8.27x |  726.81% |         12.66 |       0.12x |     -87.91% |
| ryml_yaml_tree_inplace_reuse                     |  208.69 |   8.28x |  728.13% |         12.64 |       0.12x |     -87.92% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  532.96 |  21.15x | 2014.95% |          4.95 |       0.05x |     -95.27% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  533.22 |  21.16x | 2015.95% |          4.95 |       0.05x |     -95.27% |
| ryml_yaml_tree_inplace_reserve                   |  208.56 |   8.28x |  727.63% |         12.64 |       0.12x |     -87.92% |
| ryml_yaml_tree_inplace                           |  208.06 |   8.26x |  725.65% |         12.67 |       0.12x |     -87.89% |
| ryml_yaml_tree_arena_nofilter_reserve            |  513.38 |  20.37x | 1937.22% |          5.14 |       0.05x |     -95.09% |
| ryml_yaml_tree_arena_nofilter                    |  511.47 |  20.30x | 1929.67% |          5.16 |       0.05x |     -95.07% |
| ryml_yaml_tree_arena_reuse_reserve               |  204.30 |   8.11x |  710.70% |         12.91 |       0.12x |     -87.67% |
| ryml_yaml_tree_arena_reuse                       |  204.73 |   8.12x |  712.42% |         12.88 |       0.12x |     -87.69% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  510.10 |  20.24x | 1924.22% |          5.17 |       0.05x |     -95.06% |
| ryml_yaml_tree_arena_reuse_nofilter              |  501.86 |  19.92x | 1891.51% |          5.25 |       0.05x |     -94.98% |
| ryml_yaml_tree_arena_reserve                     |  203.01 |   8.06x |  705.58% |         12.99 |       0.12x |     -87.59% |
| ryml_yaml_tree_arena                             |  203.58 |   8.08x |  707.87% |         12.95 |       0.12x |     -87.62% |
| libyaml_arena                                    |  158.96 |   6.31x |  530.81% |         16.59 |       0.16x |     -84.15% |
| libyaml_arena_reuse                              |  158.77 |   6.30x |  530.03% |         16.61 |       0.16x |     -84.13% |
| libfyaml_arena                                   |  145.05 |   5.76x |  475.60% |         18.18 |       0.17x |     -82.63% |
| yamlcpp_arena                                    |   25.20 |   1.00x |    0.00% |        104.64 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

