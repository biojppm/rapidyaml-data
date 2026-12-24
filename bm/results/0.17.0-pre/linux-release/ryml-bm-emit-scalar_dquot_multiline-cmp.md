## emit benchmark: scalar_dquot_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_dquot_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_dquot_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_dquot_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_dquot_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_dquot_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_dquot_multiline: MB/s](./ryml-bm-emit-scalar_dquot_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_dquot_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_dquot_multiline: CPU time](./ryml-bm-emit-scalar_dquot_multiline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_dquot_multiline-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                            emit benchmark: scalar_dquot_multiline                            |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  720.95 |  74.76x | 7376.35% |          0.10 |       0.01x |     -98.66% |
| ryml.tree         |  689.09 |  71.46x | 7045.98% |          0.10 |       0.01x |     -98.60% |
| fyaml_str_reserve |   47.32 |   4.91x |  390.70% |          1.53 |       0.20x |     -79.62% |
| fyaml_str         |   47.38 |   4.91x |  391.34% |          1.52 |       0.20x |     -79.65% |
| fyaml_ostream     |   47.16 |   4.89x |  389.01% |          1.53 |       0.20x |     -79.55% |
| yamlcpp_          |    9.64 |   1.00x |    0.00% |          7.49 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

