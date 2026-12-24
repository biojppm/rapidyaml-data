## parse benchmark: scalar_dquot_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_dquot_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_dquot_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_dquot_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_dquot_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_dquot_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_dquot_singleline: MB/s](./ryml-bm-parse-scalar_dquot_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_dquot_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_dquot_singleline: CPU time](./ryml-bm-parse-scalar_dquot_singleline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_dquot_singleline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                            parse benchmark: scalar_dquot_singleline                            |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  502.90 |  32.80x | 3179.69% |          0.01 |       0.03x |     -96.95% |
| ryml.ievt_noresize  |  488.38 |  31.85x | 3084.98% |          0.01 |       0.03x |     -96.86% |
| ryml.tree           |  478.33 |  31.19x | 3019.47% |          0.01 |       0.03x |     -96.79% |
| libyaml_arena       |   87.73 |   5.72x |  472.15% |          0.05 |       0.17x |     -82.52% |
| libyaml_arena_reuse |   89.42 |   5.83x |  483.16% |          0.05 |       0.17x |     -82.85% |
| libfyaml_arena      |   63.02 |   4.11x |  310.96% |          0.08 |       0.24x |     -75.67% |
| yamlcpp_arena       |   15.33 |   1.00x |    0.00% |          0.31 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

