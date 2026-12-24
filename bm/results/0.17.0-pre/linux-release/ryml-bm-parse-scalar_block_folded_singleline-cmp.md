## parse benchmark: scalar_block_folded_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_block_folded_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_block_folded_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_block_folded_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_block_folded_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_block_folded_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_folded_singleline: MB/s](./ryml-bm-parse-scalar_block_folded_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_block_folded_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_folded_singleline: CPU time](./ryml-bm-parse-scalar_block_folded_singleline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_block_folded_singleline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                        parse benchmark: scalar_block_folded_singleline                         |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  323.90 |  18.34x | 1734.49% |          0.02 |       0.05x |     -94.55% |
| ryml.ievt_noresize  |  333.65 |  18.90x | 1789.75% |          0.02 |       0.05x |     -94.71% |
| ryml.tree           |  322.87 |  18.29x | 1728.66% |          0.02 |       0.05x |     -94.53% |
| libyaml_arena       |  104.66 |   5.93x |  492.76% |          0.05 |       0.17x |     -83.13% |
| libyaml_arena_reuse |  104.56 |   5.92x |  492.24% |          0.05 |       0.17x |     -83.11% |
| libfyaml_arena      |   68.68 |   3.89x |  289.00% |          0.08 |       0.26x |     -74.29% |
| yamlcpp_arena       |   17.66 |   1.00x |    0.00% |          0.30 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

