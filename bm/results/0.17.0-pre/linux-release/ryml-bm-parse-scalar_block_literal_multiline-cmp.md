## parse benchmark: scalar_block_literal_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_block_literal_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_block_literal_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_block_literal_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_block_literal_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_block_literal_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_literal_multiline: MB/s](./ryml-bm-parse-scalar_block_literal_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_block_literal_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_literal_multiline: CPU time](./ryml-bm-parse-scalar_block_literal_multiline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_block_literal_multiline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                        parse benchmark: scalar_block_literal_multiline                         |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  584.59 |  18.79x | 1778.96% |          0.12 |       0.05x |     -94.68% |
| ryml.ievt_noresize  |  579.40 |  18.62x | 1762.30% |          0.13 |       0.05x |     -94.63% |
| ryml.tree           |  515.03 |  16.55x | 1555.38% |          0.14 |       0.06x |     -93.96% |
| libyaml_arena       |  171.31 |   5.51x |  450.63% |          0.42 |       0.18x |     -81.84% |
| libyaml_arena_reuse |  171.11 |   5.50x |  449.97% |          0.42 |       0.18x |     -81.82% |
| libfyaml_arena      |  186.59 |   6.00x |  499.74% |          0.39 |       0.17x |     -83.33% |
| yamlcpp_arena       |   31.11 |   1.00x |    0.00% |          2.33 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

