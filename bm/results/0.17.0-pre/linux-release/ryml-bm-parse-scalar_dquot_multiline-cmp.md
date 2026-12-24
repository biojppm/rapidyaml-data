## parse benchmark: scalar_dquot_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_dquot_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_dquot_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_dquot_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_dquot_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_dquot_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_dquot_multiline: MB/s](./ryml-bm-parse-scalar_dquot_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_dquot_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_dquot_multiline: CPU time](./ryml-bm-parse-scalar_dquot_multiline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_dquot_multiline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                            parse benchmark: scalar_dquot_multiline                             |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  266.49 |  10.85x |  984.74% |          0.27 |       0.09x |     -90.78% |
| ryml.ievt_noresize  |  236.26 |   9.62x |  861.67% |          0.31 |       0.10x |     -89.60% |
| ryml.tree           |  250.41 |  10.19x |  919.26% |          0.29 |       0.10x |     -90.19% |
| libyaml_arena       |  140.68 |   5.73x |  472.64% |          0.51 |       0.17x |     -82.54% |
| libyaml_arena_reuse |  141.08 |   5.74x |  474.24% |          0.51 |       0.17x |     -82.59% |
| libfyaml_arena      |  161.45 |   6.57x |  557.18% |          0.45 |       0.15x |     -84.78% |
| yamlcpp_arena       |   24.57 |   1.00x |    0.00% |          2.94 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

